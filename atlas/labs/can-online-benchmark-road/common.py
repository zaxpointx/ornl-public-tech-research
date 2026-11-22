"""Lab driver helpers (ours, not ORNL code).

Imports ORNL's code/helpers.py unchanged from the pinned clone, with the lab
shim directory (IPython stub, signal_based_preprocess_functions stand-in)
first on sys.path, then the clone's code/ directory. Nothing is written into
the clone (sys.dont_write_bytecode, plus python -B in run.sh).
"""
import contextlib
import gzip
import hashlib
import io
import json
import os
import signal
import subprocess
import sys
import threading
import time

import numpy as np

LAB = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(LAB, "..", "..", ".."))
CLONE = os.path.join(ROOT, ".cache", "src", "bench-online-695a24e")
ORNL_CODE = os.path.join(CLONE, "code")
SE = os.path.join(ROOT, ".cache", "data", "road", "road", "signal_extractions")
NPZ = os.path.join(ROOT, ".cache", "data", "road", "work-clusim")
HELPERS_SHA256 = None  # filled by load_helpers
MEM_CAP = 8 * 1024 ** 3
TIME_CAP = 1800
FREQ = 100
DBC = "unused-by-stand-in"

FULL_GRID = [(int(w), int(o)) for w in np.arange(50, 450, 50) for o in np.arange(10, w + 10, 10)]
REDUCED_GRID = [(w, d) for w in range(50, 450, 50) for d in (w // 2, w)]
B9_GRID = [(100, 50), (250, 130), (400, 200)]

TYPES = {"correlated": "correlated", "max_engine": "max_engine", "max_speedometer": "speedometer",
         "light_off": "reverse_light_off", "light_on": "reverse_light_on"}

# benign crop sources: dyno captures only (excluded: idle, highway_*); the
# training capture of the run is removed in run_grid.crop_specs
DYNO_SOURCES = ["ambient_dyno_drive_basic_long", "ambient_dyno_drive_basic_short", "ambient_dyno_drive_benign_anomaly",
                "ambient_dyno_drive_extended_long", "ambient_dyno_drive_extended_short",
                "ambient_dyno_drive_radio_infotainment", "ambient_dyno_exercise_all_bits",
                "ambient_dyno_drive_winter", "ambient_dyno_reverse"]
START_MIN = {"ambient_dyno_drive_extended_long": 100.0, "ambient_dyno_drive_extended_short": 25.0,
             "ambient_dyno_exercise_all_bits": 150.0}
START_MIN_DEFAULT = 2.0


def attack_type(name):
    for t, sub in TYPES.items():
        if sub in name:
            return t
    raise KeyError(name)


def metadata():
    ameta = json.load(open(os.path.join(SE, "attacks", "metadata.json")))
    bmeta = json.load(open(os.path.join(SE, "ambient", "metadata.json")))
    attacks = sorted(k for k in ameta if k.endswith("_masquerade") and "accelerator" not in k)
    return ameta, bmeta, attacks


def last_frame_time(name):
    z = np.load(os.path.join(NPZ, name + ".npz"))
    return max(float(z[k][-1]) for k in z.files if k.startswith("t_"))


# ------------------------------------------------------------------ guards
class Guard:
    """Wall cap via SIGALRM in the main process; memory cap on the summed RSS
    of this process and all descendants (ps polled every 0.5 s), since macOS
    does not enforce RLIMIT_AS and pool workers are separate processes."""

    def __init__(self, mem_cap=MEM_CAP, time_cap=TIME_CAP):
        self.mem_cap, self.time_cap, self.peak = mem_cap, time_cap, 0
        signal.signal(signal.SIGALRM, lambda *a: self._die("TIME CAP HIT", 98))
        signal.alarm(time_cap)
        threading.Thread(target=self._watch, daemon=True).start()

    def _tree_rss(self):
        out = subprocess.run(["ps", "-A", "-o", "pid=,ppid=,rss="], capture_output=True, text=True).stdout
        rows = [tuple(int(x) for x in ln.split()) for ln in out.splitlines() if ln.strip()]
        kids, rss = {}, {}
        for pid, ppid, r in rows:
            kids.setdefault(ppid, []).append(pid)
            rss[pid] = r * 1024
        tot, stack, seen = 0, [os.getpid()], set()
        while stack:
            p = stack.pop()
            if p in seen:
                continue
            seen.add(p)
            tot += rss.get(p, 0)
            stack += kids.get(p, [])
        return tot, seen - {os.getpid()}

    def _watch(self):
        while True:
            try:
                tot, kids = self._tree_rss()
            except Exception:  # noqa: BLE001
                time.sleep(0.5)
                continue
            self.peak = max(self.peak, tot)
            if tot > self.mem_cap:
                for k in kids:
                    with contextlib.suppress(Exception):
                        os.kill(k, signal.SIGKILL)
                self._die(f"MEMORY CAP HIT {tot}", 97)
            time.sleep(0.5)

    def _die(self, msg, code):
        sys.stderr.write(msg + "\n")
        sys.stderr.flush()
        os._exit(code)

    def info(self):
        return dict(mem_cap_bytes=self.mem_cap, time_cap_s=self.time_cap, peak_tree_rss_bytes=self.peak)


# ------------------------------------------------------------------ ORNL import
def load_helpers(interp="hold"):
    """Import ORNL helpers.py unchanged. Returns the module."""
    global HELPERS_SHA256
    os.environ["ONLINE_NPZ_DIR"] = NPZ
    os.environ["ONLINE_INTERP"] = interp
    sys.dont_write_bytecode = True
    for p in (ORNL_CODE, os.path.join(LAB, "shim")):
        if p not in sys.path:
            sys.path.insert(0, p)
    # shim first, then ORNL code/
    sys.path.remove(os.path.join(LAB, "shim"))
    sys.path.insert(0, os.path.join(LAB, "shim"))
    HELPERS_SHA256 = hashlib.sha256(open(os.path.join(ORNL_CODE, "helpers.py"), "rb").read()).hexdigest()
    with contextlib.redirect_stdout(io.StringIO()):
        import helpers  # noqa: E402  (ORNL code)
    return helpers


# ------------------------------------------------------------------ worker
_W = {}


def training_reference(h, training_name):
    """ORNL compute_correlation_training on one whole capture (one window)."""
    with contextlib.redirect_stdout(io.StringIO()):
        return h.compute_correlation_training(training_name, DBC, freq=FREQ)


def worker_init(interp, corr_list, sig_train, detector):
    signal.signal(signal.SIGINT, signal.SIG_IGN)
    h = load_helpers(interp)
    _W.update(h=h, corr_list=corr_list, sig_train=sig_train, detector=detector)


def run_task(task):
    """task = (job_id, cap_spec, injection_interval, window, offset, keep_raw)."""
    from sklearn.metrics import roc_auc_score
    job, cap, interval, w, o, keep = task
    h = _W["h"]
    t0 = time.time()
    rec = dict(job=job, w=int(w), o=int(o))
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            if _W["detector"] == "ahc":
                gt, pp, ttw = h.process_testing_capture_AHC_ROAD(cap, DBC, FREQ, np.int64(w), np.int64(o),
                                                                 _W["corr_list"][0], _W["sig_train"], interval)
            else:
                gt, pp, ttw = h.process_testing_capture_correlation_ROAD(cap, DBC, FREQ, np.int64(w), np.int64(o),
                                                                         _W["corr_list"], _W["sig_train"], interval)
    except Exception as e:  # noqa: BLE001  (B12: ORNL code has no guard)
        rec.update(error=f"{type(e).__name__}: {e}"[:300], auc=None, wall=time.time() - t0)
        return rec
    gt = [int(x) for x in gt]
    pp = [float(x) for x in pp]
    # D9: scipy 1.9.3 mstats.spearmanr returns NaN on an empty intersection where
    # (inferred) the pinned scipy 1.5.3 raised, sending ORNL's code to its except
    # branch, which scores 0 (helpers.py #L314-L327). Map NaN -> 0 and count it.
    n_nan = sum(1 for x in pp if x != x)
    if n_nan:
        pp = [0.0 if x != x else x for x in pp]
    rec["n_nan_scored_0"] = n_nan
    npos = sum(gt)
    rec.update(n=len(gt), npos=npos, nneg=len(gt) - npos, ttw=float(ttw), wall=time.time() - t0,
               n_empty_score0=sum(1 for x in pp if x == 0.0))
    rec["auc"] = float(roc_auc_score(gt, pp)) if 0 < npos < len(gt) else None
    if keep:
        rec.update(gt=gt, pp=[round(x, 6) for x in pp])
    return rec


# ------------------------------------------------------------------ aggregation (ORNL metrics cell 72 logic)
def type_stats(per_capture, grid):
    """per_capture: {capture: {(w,o): auc or None}}. Element-wise mean across
    captures (NaN-propagating, like ORNL's np.array(...).mean(axis=0)), then
    nanmean/nanstd/nanmedian/min/max over grid cells."""
    caps = sorted(per_capture)
    mat = np.array([[np.nan if per_capture[c].get(k) is None else per_capture[c][k] for k in grid] for c in caps])
    avg = mat.mean(axis=0)
    ok = ~np.isnan(avg)
    if not ok.any():
        return dict(n_cells=0)
    i_min, i_max = int(np.nanargmin(avg)), int(np.nanargmax(avg))
    return dict(n_cells=int(ok.sum()), mean=float(np.nanmean(avg)), std=float(np.nanstd(avg)),
                median=float(np.nanmedian(avg)), min=float(avg[i_min]), min_at=list(grid[i_min]),
                max=float(avg[i_max]), max_at=list(grid[i_max]))


def dump(obj, path):
    if path.endswith(".gz"):
        with gzip.open(path, "wt") as f:
            json.dump(obj, f, separators=(",", ":"))
    else:
        with open(path, "w") as f:
            json.dump(obj, f, indent=1, sort_keys=False, default=str)
