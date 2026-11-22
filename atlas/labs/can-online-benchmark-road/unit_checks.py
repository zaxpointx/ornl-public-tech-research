"""Stand-in unit checks against ORNL-printed outputs (reconstruction.md section 3),
plus pin and isolation checks. Ours, not ORNL code. Run before any AUC."""
import contextlib
import io
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

out_path = sys.argv[1]
guard = C.Guard()
res = {}
git = lambda *a: subprocess.run(["git", "-C", C.CLONE, *a], capture_output=True, text=True).stdout.strip()  # noqa: E731
res["clone_head"] = git("rev-parse", "HEAD")
res["clone_status_porcelain"] = git("status", "--porcelain")
res["helpers_blob"] = git("rev-parse", "HEAD:code/helpers.py")
h = C.load_helpers("hold")
res["helpers_sha256"] = C.HELPERS_SHA256
res["helpers_file"] = h.__file__
import signal_based_preprocess_functions as sbp  # noqa: E402
res["standin_file"] = sbp.__file__
res["sys_path_head"] = sys.path[:4]
res["sys_flags"] = dict(isolated=sys.flags.isolated, no_user_site=sys.flags.no_user_site,
                        dont_write_bytecode=sys.flags.dont_write_bytecode,
                        ignore_environment=sys.flags.ignore_environment, hash_randomization=sys.flags.hash_randomization)
res["pythonhashseed"] = os.environ.get("PYTHONHASHSEED")

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

def shape_check(name, f, want_shape, want_nonconst):
    arr, tp, tups = sbp.capture_to_mv_signal_timeseries(name, None, min_hz_msgs=f)
    df = pd.DataFrame({f"{t[0]}_{t[1]}": arr[:, i] for i, t in enumerate(tups)})
    nonconst = df.loc[:, (df != df.iloc[0]).any()].shape[1]
    return dict(capture=name, f=f, shape=list(arr.shape), want_shape=list(want_shape), nonconst=nonconst,
                want_nonconst=want_nonconst, ids=sorted({t[0] for t in tups}), total_length=float(tp[-1]),
                nan_cells=int(np.isnan(arr).sum()), dt_ok=bool(np.allclose(np.diff(tp), 1 / f)),
                ok=(tuple(arr.shape) == tuple(want_shape) and nonconst == want_nonconst))

res["shape_checks"] = [
    shape_check("ambient_dyno_drive_basic_long", 100, (125100, 47), 35),
    shape_check("ambient_dyno_drive_basic_long", 10, (12510, 337), 211),
    shape_check("correlated_signal_attack_1_masquerade", 100, (3400, 47), 32),
    shape_check("correlated_signal_attack_1_masquerade", 10, (340, 344), 157),
]
# ORNL-printed values, 10 Hz, basic_long row 0 (reconstruction.md 2.3)
arr, tp, tups = sbp.capture_to_mv_signal_timeseries("ambient_dyno_drive_basic_long", None, min_hz_msgs=10)
col = {f"{t[0]}_{t[1]}": i for i, t in enumerate(tups)}
res["value_checks"] = dict(
    row0_14=[float(arr[0, col[f"14_{i}"]]) for i in range(3)], want_row0_14=[148, 1, 15026],
    row0_51=[float(arr[0, col[f"51_{i}"]]) for i in range(7)], want_row0_51=[0, -6, 0, 3, 2, 0, 125],
    row12507_14_2=float(arr[12507, col["14_2"]]), want_14_2=15011,
    row12507_51_1=float(arr[12507, col["51_1"]]), want_51_1=-19)
# label geometry at w=100, o=1 on correlated_1 (ORNL printed 3301 intervals, 2186 pos / 1114 neg)
ameta, bmeta, attacks = C.metadata()
iv = ameta["correlated_signal_attack_1_masquerade"]["injection_interval"]
arr, tp, tups = sbp.capture_to_mv_signal_timeseries("correlated_signal_attack_1_masquerade", None, min_hz_msgs=100)
ints = h.create_time_intervals(tp[-1], 100 / 100, 1 / 100)
lab = [1 if ((e > iv[0] and s < iv[0]) or (s > iv[0] and e < iv[1]) or (s < iv[1] and e > iv[1])) else 0 for s, e in ints]
with contextlib.redirect_stdout(io.StringIO()):
    part = h.process_multivariate_signals(arr, tups, 100, 1)
res["label_check_w100_o1"] = dict(n_intervals=len(ints), n_partitions=len(part), pos=sum(lab), neg=len(lab) - sum(lab),
                                  want="3301 intervals, 2186 pos / 1114 neg (ORNL bf3e3db 18. ...correlation-ROAD-quick cell 33)")
# per-capture inputs at 100 Hz for all 13 attacks
res["attack_inputs_100hz"] = {}
for k in attacks:
    arr, tp, tups = sbp.capture_to_mv_signal_timeseries(k, None, min_hz_msgs=100)
    df = pd.DataFrame({f"{t[0]}_{t[1]}": arr[:, i] for i, t in enumerate(tups)})
    nc = df.loc[:, (df != df.iloc[0]).any()]
    res["attack_inputs_100hz"][k] = dict(shape=list(arr.shape), nonconst=nc.shape[1], ids=sorted({t[0] for t in tups}),
                                         has_0x4e7=any(t[0] == 0x4E7 for t in tups),
                                         d0_5_nonconst=("208_5" in nc.columns), d0_2_nonconst=("208_2" in nc.columns))
# duplicate pitfall: crop sources are ambient metadata keys only
res["crop_sources_in_ambient_keys"] = all(s in bmeta for s in C.DYNO_SOURCES)
res["crop_sources_not_attack_names"] = not any(s in ameta for s in C.DYNO_SOURCES)
res["all_ok"] = all(c["ok"] for c in res["shape_checks"]) and res["clone_status_porcelain"] == ""
res["guard"] = guard.info()
C.dump(res, out_path)
print(json.dumps({k: res[k] for k in ("all_ok", "label_check_w100_o1", "value_checks")}, indent=1))
for c in res["shape_checks"]:
    print(c["capture"], c["f"], c["shape"], c["want_shape"], c["nonconst"], c["want_nonconst"], c["ok"])
