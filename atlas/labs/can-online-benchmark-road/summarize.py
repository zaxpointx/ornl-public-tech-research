"""Summarize raw/*.json into results CSVs and results.json. Ours, not ORNL code.
Aggregation mirrors ORNL's metrics notebook (cell 72 onward): per-capture AUC
per (w, o), element-wise mean per attack type, then nanmean / nanstd /
nanmedian / min / max over grid cells.
Usage: python -I summarize.py <raw dir> <lab dir>"""
import csv
import gzip
import json
import math
import os
import sys

import numpy as np

raw, lab = sys.argv[1:3]
TYPES = ["correlated", "max_engine", "max_speedometer", "light_off", "light_on"]


def merge(names):
    """Pool several crop runs (different seeds) into one, renumbering reps."""
    runs = [x for x in (load(n) for n in names) if x is not None]
    if not runs:
        return None
    out = dict(runs[0], jobs=[], records=[], n_errors=0, wall_s=0.0, merged_from=[])
    rep_off = 0
    for n, ru in zip(names, runs):
        joff = len(out["jobs"])
        for j in ru["jobs"]:
            out["jobs"].append(dict(j, rep=j["rep"] + rep_off))
        for rec in ru["records"]:
            out["records"].append(dict(rec, job=rec["job"] + joff))
        rep_off += 1 + max(j["rep"] for j in ru["jobs"])
        out["n_errors"] += ru["n_errors"]
        out["wall_s"] += ru["wall_s"]
        out["merged_from"].append(dict(file=n, seed=ru["args"]["seed"], reps=ru["args"]["reps"],
                                       crop_rejections=ru.get("crop_rejections")))
    return out


def load(name):
    if isinstance(name, list):
        return merge(name)
    p = os.path.join(raw, name)
    if not os.path.exists(p) and os.path.exists(p + ".gz"):
        p += ".gz"   # large raw files are stored gzipped
    if not os.path.exists(p):
        return None
    return json.load(gzip.open(p, "rt") if p.endswith(".gz") else open(p))


def per_capture(run, rep=None):
    """{type: {attack: {(w,o): auc}}} for one replicate."""
    out = {}
    jobs = run["jobs"]
    for r in run["records"]:
        j = jobs[r["job"]]
        if rep is not None and j["rep"] != rep:
            continue
        out.setdefault(j["type"], {}).setdefault(j["attack"], {})[(r["w"], r["o"])] = r["auc"]
    return out


def stats(caps, grid):
    mat = np.array([[np.nan if caps[c].get(k) is None else caps[c][k] for k in grid] for c in sorted(caps)])
    avg = mat.mean(axis=0)
    if np.isnan(avg).all():
        return dict(n_cells=0, mean=np.nan, std=np.nan, median=np.nan, min=np.nan, max=np.nan, min_at=None, max_at=None)
    i0, i1 = int(np.nanargmin(avg)), int(np.nanargmax(avg))
    return dict(n_cells=int((~np.isnan(avg)).sum()), mean=float(np.nanmean(avg)), std=float(np.nanstd(avg)),
                median=float(np.nanmedian(avg)), min=float(avg[i0]), min_at=list(grid[i0]),
                max=float(avg[i1]), max_at=list(grid[i1]))


def run_stats(run, rep=None):
    grid = [tuple(g) for g in run["grid"]]
    pc = per_capture(run, rep)
    return {t: stats(pc[t], grid) for t in TYPES if t in pc}


def capture_aucs(run):
    grid = [tuple(g) for g in run["grid"]]
    pc = per_capture(run)
    rows = []
    for t in TYPES:
        for a, d in sorted(pc.get(t, {}).items()):
            v = np.array([np.nan if d.get(k) is None else d[k] for k in grid])
            rows.append(dict(type=t, attack=a, mean=float(np.nanmean(v)), min=float(np.nanmin(v)), max=float(np.nanmax(v)),
                             n_cells=int((~np.isnan(v)).sum())))
    return rows


def r(x, n=3):
    return None if x is None or (isinstance(x, float) and math.isnan(x)) else round(x, n)


ref = load("paper_reference.json")["ref"]
res = dict(timings={}, runs={})
for f in sorted(os.listdir(raw)):
    if f.endswith(".time") and not f.startswith("summarize"):
        txt = open(os.path.join(raw, f)).read()
        try:
            real = float([ln for ln in txt.splitlines() if " real " in ln][0].split()[0])
            rss = int([ln for ln in txt.splitlines() if "maximum resident set size" in ln][0].split()[0])
        except IndexError:
            continue
        res["timings"][f[:-5]] = dict(wall_s=real, main_peak_rss_bytes=rss)

# ------------------------------------------------------------ R0
r0_rows = []
for name, label in [("r0_basic_hold_full.json.gz", "basic_long, hold"), ("r0_highway_hold_full.json", "highway_long, hold"),
                    ("r0_basic_linear_full.json", "basic_long, linear"),
                    ("r0_highway_linear_full.json", "highway_long, linear")]:
    run = load(name)
    if run is None:
        continue
    det = run["args"]["detector"]
    s = run_stats(run)
    res["runs"][name] = dict(stats=s, n_errors=run["n_errors"], wall_s=run["wall_s"], guard=run["guard"],
                             training_signals=run["training"]["n_signals_after_constant_filter"],
                             ttw_ms_median=float(np.median([x["ttw"] for x in run["records"] if "ttw" in x]) * 1e3),
                             per_capture=capture_aucs(run))
    for t in TYPES:
        p = ref["AHC" if det == "ahc" else det][t]
        o = s[t]
        r0_rows.append(dict(detector=det, run=label, type=t, paper_mean=r(p["mean"]), ours_mean=r(o["mean"]),
                            d_mean=r(o["mean"] - p["mean"]), paper_median=r(p["median"]), ours_median=r(o["median"]),
                            paper_std=r(p["std"]), ours_std=r(o["std"]),
                            paper_min=r(p["min"]), ours_min=r(o["min"]), d_min=r(o["min"] - p["min"]),
                            paper_min_at=p["min_at"], ours_min_at=o["min_at"],
                            paper_max=r(p["max"]), ours_max=r(o["max"]), d_max=r(o["max"] - p["max"]),
                            paper_max_at=p["max_at"], ours_max_at=o["max_at"]))
for name in ["q3_corr_attacks_full.json"]:
    run = load(name)
    if run is None:
        continue
    s = run_stats(run)
    res["runs"][name] = dict(stats=s, n_errors=run["n_errors"], wall_s=run["wall_s"], per_capture=capture_aucs(run))
    for t in TYPES:
        p, o = ref["correlation"][t], s[t]
        r0_rows.append(dict(detector="correlation", run="highway_long, hold", type=t, paper_mean=r(p["mean"]), ours_mean=r(o["mean"]),
                            d_mean=r(o["mean"] - p["mean"]), paper_median=r(p["median"]), ours_median=r(o["median"]),
                            paper_std=r(p["std"]), ours_std=r(o["std"]), paper_min=r(p["min"]), ours_min=r(o["min"]),
                            d_min=r(o["min"] - p["min"]), paper_min_at=p["min_at"], ours_min_at=o["min_at"],
                            paper_max=r(p["max"]), ours_max=r(o["max"]), d_max=r(o["max"] - p["max"]),
                            paper_max_at=p["max_at"], ours_max_at=o["max_at"]))


def write_csv(rows, name):
    if not rows:
        return
    with open(os.path.join(lab, name), "w", newline="") as f:
        keys = []
        for row in rows:
            keys += [k for k in row if k not in keys]
        w = csv.DictWriter(f, fieldnames=keys, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


write_csv(r0_rows, "results_r0.csv")

# B9
a, b = load("b9_seed0.json"), load("b9_seed1.json")
if a and b:
    d = [abs(x["auc"] - y["auc"]) for x, y in zip(a["records"], b["records"]) if x["auc"] is not None and y["auc"] is not None]
    res["b9"] = dict(n_configs=len(d), max_abs_dauc=max(d), seeds=[a["pythonhashseed"], b["pythonhashseed"]])


# ------------------------------------------------------------ null bands
def null_dist(run, exclude_source=None):
    """Per replicate: per-type stats; replicates dropping crops from one source
    are skipped entirely when exclude_source is set."""
    reps = sorted({j["rep"] for j in run["jobs"]})
    out = []
    for rep in reps:
        if exclude_source and any(j["source"] == exclude_source for j in run["jobs"] if j["rep"] == rep):
            # rebuild this replicate without the excluded source's crops, per type
            grid = [tuple(g) for g in run["grid"]]
            pc = {}
            for rec in run["records"]:
                j = run["jobs"][rec["job"]]
                if j["rep"] != rep or j["source"] == exclude_source:
                    continue
                pc.setdefault(j["type"], {}).setdefault(j["attack"], {})[(rec["w"], rec["o"])] = rec["auc"]
            out.append({t: stats(pc[t], grid) for t in pc})
        else:
            out.append(run_stats(run, rep))
    return out


def band(vals):
    v = np.array([x for x in vals if x is not None and not math.isnan(x)])
    if not len(v):
        return dict(n=0)
    return dict(n=len(v), p05=float(np.percentile(v, 5)), p50=float(np.percentile(v, 50)), p95=float(np.percentile(v, 95)),
                min=float(v.min()), max=float(v.max()))


def pct_rank(x, vals):
    v = np.array([y for y in vals if y is not None and not math.isnan(y)])
    return float((v <= x).mean()) if len(v) else None


def p_upper(x, vals):
    """Empirical upper-tail p, (1 + #null >= x) / (n + 1)."""
    v = np.array([y for y in vals if y is not None and not math.isnan(y)])
    return float((1 + (v >= x).sum()) / (len(v) + 1)) if len(v) and x is not None else None


def p_lower(x, vals):
    v = np.array([y for y in vals if y is not None and not math.isnan(y)])
    return float((1 + (v <= x).sum()) / (len(v) + 1)) if len(v) and x is not None else None


def null_rows(null_run, real_run, label, det, extra_real=None):
    rows = []
    dist = null_dist(null_run)
    dist_na = null_dist(null_run, exclude_source="ambient_dyno_drive_benign_anomaly")
    real = run_stats(real_run) if real_run else {}
    pref = ref["AHC" if det == "ahc" else det]
    hl_null = [np.mean([d[t]["max"] for t in TYPES]) for d in dist if all(t in d for t in TYPES)]
    for t in TYPES:
        mu = [d[t]["mean"] for d in dist if t in d]
        mx = [d[t]["max"] for d in dist if t in d]
        mu_na = [d[t]["mean"] for d in dist_na if t in d]
        bm, bx, bna = band(mu), band(mx), band(mu_na)
        row = dict(detector=det, null=label, type=t, null_reps=bm.get("n"),
                   null_mean_p05=r(bm.get("p05")), null_mean_p50=r(bm.get("p50")), null_mean_p95=r(bm.get("p95")),
                   null_mean_min=r(bm.get("min")), null_mean_max=r(bm.get("max")),
                   null_mean_p05_no_anomaly=r(bna.get("p05")), null_mean_p95_no_anomaly=r(bna.get("p95")),
                   null_max_p05=r(bx.get("p05")), null_max_p50=r(bx.get("p50")), null_max_p95=r(bx.get("p95")),
                   paper_mean=r(pref[t]["mean"]), paper_mean_in_band=bm.get("n", 0) > 0 and bm["p05"] <= pref[t]["mean"] <= bm["p95"],
                   paper_mean_pct_rank=r(pct_rank(pref[t]["mean"], mu), 2),
                   paper_mean_p_upper=r(p_upper(pref[t]["mean"], mu), 3), paper_mean_p_lower=r(p_lower(pref[t]["mean"], mu), 3),
                   paper_max=r(pref[t]["max"]), paper_max_le_null_p95=bx.get("n", 0) > 0 and pref[t]["max"] <= bx["p95"],
                   paper_max_pct_rank=r(pct_rank(pref[t]["max"], mx), 2), paper_max_p_upper=r(p_upper(pref[t]["max"], mx), 3))
        if t in real:
            row.update(ours_real_mean=r(real[t]["mean"]), ours_real_mean_pct_rank=r(pct_rank(real[t]["mean"], mu), 2),
                       ours_real_mean_p_upper=r(p_upper(real[t]["mean"], mu), 3), ours_real_mean_p_lower=r(p_lower(real[t]["mean"], mu), 3),
                       ours_real_max=r(real[t]["max"]), ours_real_max_pct_rank=r(pct_rank(real[t]["max"], mx), 2))
        if extra_real:
            for k, s in extra_real.items():
                if t in s:
                    row[f"{k}_mean"] = r(s[t]["mean"])
                    row[f"{k}_mean_pct_rank"] = r(pct_rank(s[t]["mean"], mu), 2)
                    row[f"{k}_mean_p_upper"] = r(p_upper(s[t]["mean"], mu), 3)
                    row[f"{k}_n_cells"] = s[t]["n_cells"]
        rows.append(row)
    hl_paper = float(np.mean([pref[t]["max"] for t in TYPES]))
    hl_real = float(np.mean([real[t]["max"] for t in TYPES])) if len(real) == 5 else None
    head = dict(statistic="mean over 5 types of the grid maximum", paper=hl_paper, ours_real=hl_real, null=band(hl_null),
                paper_pct_rank=pct_rank(hl_paper, hl_null), paper_p_upper=p_upper(hl_paper, hl_null),
                ours_real_pct_rank=pct_rank(hl_real, hl_null) if hl_real else None,
                ours_real_p_upper=p_upper(hl_real, hl_null) if hl_real else None)
    return rows, head, dist


q_rows = []
for null_name, real_name, label, det, extras in [
        ("q1_crops_reduced_s0.json", "r0_highway_hold_reduced.json", "reduced grid, 20 reps", "ahc",
         {"q2_preinj_scaled": "q2_preinj_scaled_reduced.json"}),
        (["q1_crops_full_s100.json", "q1_crops_full_s101.json", "q1_crops_full_s102.json"], "r0_highway_hold_full.json",
         "full grid, pooled seeds 100-102", "ahc",
         {"q2_preinj_scaled": "q2_preinj_scaled_full.json", "q2_preinj_half": "q2_preinj_half_full.json"}),
        ("q3_corr_crops_reduced_s0.json", "q3_corr_attacks_reduced.json", "reduced grid, 20 reps", "correlation",
         {"q2_preinj_scaled": "q3_corr_preinj_scaled_reduced.json"})]:
    nr = load(null_name)
    if nr is None:
        continue
    rr = load(real_name)
    ex = {k: run_stats(load(v)) for k, v in extras.items() if load(v) is not None}
    rows, head, dist = null_rows(nr, rr, label, det, ex)
    q_rows += rows
    key = null_name if isinstance(null_name, str) else "+".join(null_name)
    res["runs"][key] = dict(merged_from=nr.get("merged_from"), crop_rejections=nr.get("crop_rejections"), headline=head, n_errors=nr["n_errors"], wall_s=nr["wall_s"], guard=nr["guard"],
                                  sources=sorted({j["source"] for j in nr["jobs"]}),
                                  source_counts={s: sum(1 for j in nr["jobs"] if j["source"] == s) for s in sorted({j["source"] for j in nr["jobs"]})},
                                  per_rep=[{t: dict(mean=r(d[t]["mean"]), max=r(d[t]["max"])) for t in d} for d in dist])
    if rr is not None:
        res["runs"].setdefault(real_name, {})["stats"] = run_stats(rr)
    for k, v in extras.items():
        run = load(v)
        if run is not None:
            res["runs"][v] = dict(stats=run_stats(run), n_errors=run["n_errors"], per_capture=capture_aucs(run),
                                  jobs=[dict(attack=j["attack"], segment_s=j.get("segment_s"), interval=j["interval"]) for j in run["jobs"]],
                                  configs_dropped_single_class=sum(1 for x in run["records"] if x.get("auc") is None and not x.get("error")),
                                  configs_total=len(run["records"]))
write_csv(q_rows, "results_null.csv")
json.dump(res, open(os.path.join(lab, "results.json"), "w"), indent=1, default=str)
for row in r0_rows:
    print(row["detector"], row["run"], row["type"], "mean", row["paper_mean"], row["ours_mean"], row["d_mean"],
          "max", row["paper_max"], row["ours_max"], row["d_max"], "min", row["paper_min"], row["ours_min"])
for row in q_rows:
    print({k: v for k, v in row.items() if k in ("detector", "null", "type", "null_mean_p05", "null_mean_p95", "paper_mean",
                                                  "paper_mean_pct_rank", "ours_real_mean", "ours_real_mean_pct_rank",
                                                  "null_max_p95", "paper_max", "paper_max_pct_rank", "q2_preinj_scaled_mean")})
for k, v in res["runs"].items():
    if "headline" in v:
        print(k, v["headline"])
