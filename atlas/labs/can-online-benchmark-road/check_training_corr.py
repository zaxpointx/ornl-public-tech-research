"""Compare ORNL's printed 100 Hz training correlation matrix (deleted notebook
`20. Streaming-detector-AHC-ROAD-quick.ipynb` cell 18 at bf3e3db, read with
`git show`, parsed as text, never executed) with the training reference our
stand-in feeds to ORNL helpers.compute_correlation_training, under zero-order
hold and linear interpolation. Ours, not ORNL code.
Usage: python -s -B check_training_corr.py <out.json>"""
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

out = sys.argv[1]
guard = C.Guard()
nb = json.loads(subprocess.run(["git", "-C", C.CLONE, "show", "bf3e3db:notebooks/20. Streaming-detector-AHC-ROAD-quick.ipynb"],
                               capture_output=True, text=True, check=True).stdout)
cell = nb["cells"][18]
txt = "".join("".join(o.get("data", {}).get("text/plain", []) or o.get("text", [])) for o in cell["outputs"])
# parse pandas wide print: blocks of a header line of column names then rows
printed = {}
cols = None
for ln in txt.splitlines():
    toks = ln.replace("\\", "").split()
    if not toks:
        continue
    if all(re.fullmatch(r"\d+_\d+|\.\.\.", t) for t in toks) and ln.startswith(" "):
        cols = toks
        continue
    if cols and re.fullmatch(r"\d+_\d+", toks[0]) and len(toks) - 1 == len(cols):
        for c, v in zip(cols, toks[1:]):
            if v != "..." and c != "...":
                printed[(toks[0], c)] = float(v)
res = dict(source="bf3e3db notebooks/20. Streaming-detector-AHC-ROAD-quick.ipynb cell 18", n_printed_cells=len(printed),
           printed_rows=sorted({k[0] for k in printed}, key=lambda s: tuple(map(int, s.split("_")))),
           printed_cols=sorted({k[1] for k in printed}, key=lambda s: tuple(map(int, s.split("_")))))
for interp in ("hold", "linear"):
    os.environ["ONLINE_INTERP"] = interp
    h = C.load_helpers(interp)
    import signal_based_preprocess_functions as sbp
    sbp.INTERP = interp
    sbp._OUT.clear()
    corr_list, sig = C.training_reference(h, "ambient_dyno_drive_basic_long")
    m = corr_list[0]
    diffs = {}
    missing = []
    for (a, b), v in printed.items():
        if a in m.index and b in m.columns:
            diffs[f"{a}|{b}"] = float(m.loc[a, b]) - v
        else:
            missing.append(f"{a}|{b}")
    ad = sorted(abs(x) for x in diffs.values())
    res[interp] = dict(n_signals=len(sig), signals_match_printed_rows=sorted(sig) == sorted(res["printed_rows"]),
                       n_compared=len(diffs), n_missing=len(missing), max_abs_diff=max(ad) if ad else None,
                       median_abs_diff=ad[len(ad) // 2] if ad else None,
                       n_within_print_rounding=sum(1 for x in ad if x <= 1.5e-6),
                       worst=sorted(diffs.items(), key=lambda kv: -abs(kv[1]))[:8])
res["guard"] = guard.info()
C.dump(res, out)
print(json.dumps({k: v for k, v in res.items() if k in ("n_printed_cells", "hold", "linear")}, indent=1))
