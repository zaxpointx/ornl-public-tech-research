"""Run ORNL's per-window detector code over a window grid (ours: driver; ORNL:
helpers.process_testing_capture_AHC_ROAD / _correlation_ROAD, unchanged).

Mirrors ORNL's process_testing_captures_parallel_*_ROAD loop (helpers.py
#L652-L675) but passes ROAD keys directly (B10/B11), catches per-config
exceptions (B12) and parallelises over (capture, window, offset).

Sets:
  attacks  the 13 masquerade captures, labels from attacks/metadata.json (R0)
  crops    length-matched benign crops, each labelled with its attack's
           injection_interval (Q1 null)
  preinj   attack captures cut to [0, floor(a)), fake interval (Q2)

Usage (from run.sh): python -s -B run_grid.py --set attacks --detector ahc
   --training ambient_dyno_drive_basic_long --interp hold --grid full --out F
"""
import argparse
import math
import multiprocessing as mp
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402


FAST_IDS = (14, 51, 167, 208, 293, 852, 1505, 1760)   # the 8 IDs that pass the 100 Hz filter in every attack capture
MAX_GAP = 0.1   # s; attack captures never exceed 0.018 s on these IDs (deviation D7)
_TIMES = {}


def crop_valid(src, t0, t1):
    """D7 screen: every fast ID has frames across [t0, t1) with no gap > MAX_GAP
    (including from t0 to its first frame and from its last frame to t1)."""
    import numpy as np
    if src not in _TIMES:
        z = np.load(os.path.join(C.NPZ, src + ".npz"))
        _TIMES[src] = {a: z[f"t_{a}"] for a in FAST_IDS}
    for a in FAST_IDS:
        t = _TIMES[src][a]
        tt = t[(t >= t0) & (t < t1)]
        if len(tt) < 2 or tt[0] - t0 > MAX_GAP or t1 - tt[-1] > MAX_GAP or np.max(np.diff(tt)) > MAX_GAP:
            return False
    return True


def crop_specs(attacks, ameta, bmeta, training, reps, seed, sources, screen=True):
    import numpy as np
    rng = np.random.default_rng(seed)
    srcs = [s for s in sources if s != training]
    out = []
    rejected = {}
    for r in range(reps):
        for k in attacks:
            T = C.last_frame_time(k)
            grid_end = math.ceil(T)
            ok = [s for s in srcs if bmeta[s]["elapsed_sec"] - C.START_MIN.get(s, C.START_MIN_DEFAULT) > grid_end + 1]
            for _ in range(10000):
                s = ok[int(rng.integers(len(ok)))]
                lo = C.START_MIN.get(s, C.START_MIN_DEFAULT)
                hi = bmeta[s]["elapsed_sec"] - grid_end - 0.5
                t0 = round(float(rng.uniform(lo, hi)), 3)
                if not screen or crop_valid(s, t0, t0 + T):
                    break
                rejected[s] = rejected.get(s, 0) + 1
            out.append(dict(rep=r, attack=k, type=C.attack_type(k), source=s, t0=t0,
                            spec=f"{s}|{t0}|{round(t0 + T, 6)}|{grid_end}",
                            interval=ameta[k]["injection_interval"]))
    crop_specs.rejected = rejected
    return out


def preinj_specs(attacks, ameta, labels):
    out = []
    for k in attacks:
        a, b = ameta[k]["injection_interval"]
        T = ameta[k]["elapsed_sec"]
        Ls = math.floor(a)
        fake = [Ls * a / T, Ls * b / T] if labels == "scaled" else [Ls / 2, float(Ls)]
        out.append(dict(rep=0, attack=k, type=C.attack_type(k), source=k, t0=0.0,
                        spec=f"{k}|0|{Ls}|{Ls}", interval=fake, segment_s=Ls))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", required=True, choices=["attacks", "crops", "preinj"])
    ap.add_argument("--detector", default="ahc", choices=["ahc", "correlation"])
    ap.add_argument("--training", default="ambient_dyno_drive_basic_long")
    ap.add_argument("--interp", default="hold", choices=["hold", "linear"])
    ap.add_argument("--grid", default="full", choices=["full", "reduced", "b9"])
    ap.add_argument("--reps", type=int, default=1)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--labels", default="scaled", choices=["scaled", "half"])
    ap.add_argument("--keep-raw", action="store_true")
    ap.add_argument("--no-screen", action="store_true", help="crops: skip the D7 bus-gap screen")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    guard = C.Guard()
    t_start = time.time()
    h = C.load_helpers(a.interp)
    ameta, bmeta, attacks = C.metadata()
    grid = dict(full=C.FULL_GRID, reduced=C.REDUCED_GRID, b9=C.B9_GRID)[a.grid]
    if a.set == "attacks":
        jobs = [dict(rep=0, attack=k, type=C.attack_type(k), source=k, t0=0.0, spec=k,
                     interval=ameta[k]["injection_interval"]) for k in attacks]
    elif a.set == "crops":
        jobs = crop_specs(attacks, ameta, bmeta, a.training, a.reps, a.seed, C.DYNO_SOURCES, screen=not a.no_screen)
    else:
        jobs = preinj_specs(attacks, ameta, a.labels)

    t0 = time.time()
    corr_list, sig_train = C.training_reference(h, a.training)
    train_info = dict(name=a.training, n_signals_after_constant_filter=len(sig_train),
                      signals=sorted(sig_train), wall_s=round(time.time() - t0, 1))
    print("training", a.training, len(sig_train), "signals", train_info["wall_s"], "s", flush=True)

    # stand-in shapes per job (main process, cheap, memoised per spec)
    import signal_based_preprocess_functions as sbp
    for j in sorted(jobs, key=lambda j: j["source"]):
        arr, tp, tups = sbp.capture_to_mv_signal_timeseries(j["spec"], None, min_hz_msgs=C.FREQ)
        j.update(n_rows=int(arr.shape[0]), n_signals=int(arr.shape[1]), n_ids=len({t[0] for t in tups}),
                 total_length=float(tp[-1]))
    sbp._OUT.clear()
    sbp._SRC.clear()

    tasks = [(i, j["spec"], j["interval"], w, o, a.keep_raw) for i, j in enumerate(jobs) for (w, o) in grid]
    # group by job so workers share the memoised stand-in output; small offsets first within a job
    # and group jobs by source so each worker keeps few parsed sources in memory
    tasks.sort(key=lambda t: (jobs[t[0]]["source"], t[0], t[4]))
    print("jobs", len(jobs), "tasks", len(tasks), flush=True)
    recs = []
    ctx = mp.get_context("spawn")
    with ctx.Pool(a.workers, initializer=C.worker_init, initargs=(a.interp, corr_list, sig_train, a.detector)) as pool:
        for n, rec in enumerate(pool.imap_unordered(C.run_task, tasks, chunksize=1), 1):
            recs.append(rec)
            if n % max(1, len(tasks) // 20) == 0:
                print(f"{n}/{len(tasks)} {time.time() - t_start:.0f}s", flush=True)
    recs.sort(key=lambda r: (r["job"], r["w"], r["o"]))
    errors = [r for r in recs if r.get("error")]
    out = dict(args=vars(a), helpers_sha256=C.HELPERS_SHA256, pythonhashseed=os.environ.get("PYTHONHASHSEED"),
               training=train_info, grid=grid, jobs=jobs, crop_rejections=getattr(crop_specs, "rejected", None), n_errors=len(errors),
               errors=errors[:20], records=recs, wall_s=round(time.time() - t_start, 1), guard=guard.info())
    C.dump(out, a.out)
    print("done", len(recs), "records", len(errors), "errors", out["wall_s"], "s",
          "peak_tree_rss", guard.peak, flush=True)


if __name__ == "__main__":
    main()
