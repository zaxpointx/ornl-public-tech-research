"""Diagnose NaN scores from ORNL's correlation detector (helpers.py #L281-L345)
under scipy 1.9.3. Ours, not ORNL code. For a few configs, count NaN scores and
record intersection sizes and whether either upper triangle is constant.
Usage: python -s -B diag_corr_nan.py <out.json>"""
import contextlib
import io
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

out = sys.argv[1]
guard = C.Guard()
h = C.load_helpers("hold")
import scipy  # noqa: E402
from scipy.stats.mstats import spearmanr  # noqa: E402

corr_list, sig = C.training_reference(h, "ambient_highway_street_driving_long")
ameta, bmeta, attacks = C.metadata()
res = dict(scipy=scipy.__version__, configs=[])
for k in attacks:
    for w, o in [(50, 10), (100, 50), (400, 200)]:
        with contextlib.redirect_stdout(io.StringIO()):
            gt, pp, ttw = h.process_testing_capture_correlation_ROAD(k, C.DBC, C.FREQ, np.int64(w), np.int64(o), corr_list, sig,
                                                                     ameta[k]["injection_interval"])
            mats, tp = h.compute_correlation_distribution_testing(k, C.DBC, C.FREQ, np.int64(w), np.int64(o))
        pp = np.array(pp, dtype=float)
        nan_idx = np.flatnonzero(np.isnan(pp))
        detail = []
        for i in nan_idx[:3]:
            inter = list(set(sig).intersection(set(mats[i].columns.values)))
            u1 = h.upper(corr_list[0].loc[inter, inter])
            u2 = h.upper(mats[i].loc[inter, inter])
            r = spearmanr(u1, u2)
            detail.append(dict(window=int(i), n_intersection=len(inter), n_upper=len(u1),
                               u1_constant=bool(np.ptp(u1) == 0) if len(u1) else None,
                               u2_constant=bool(np.ptp(u2) == 0) if len(u2) else None,
                               u2_has_nan=bool(np.isnan(u2).any()), corr=str(r.correlation), p=str(r.pvalue),
                               p_type=type(r.pvalue).__name__))
        res["configs"].append(dict(attack=k, w=w, o=o, n=len(pp), n_nan=int(len(nan_idx)), nan_labels=[int(gt[i]) for i in nan_idx][:20],
                                   detail=detail))
res["total_nan"] = sum(c["n_nan"] for c in res["configs"])
res["guard"] = guard.info()
C.dump(res, out)
print("scipy", scipy.__version__, "total NaN", res["total_nan"])
for c in res["configs"]:
    if c["n_nan"]:
        print(c["attack"], c["w"], c["o"], c["n_nan"], "/", c["n"], c["detail"][:1])
