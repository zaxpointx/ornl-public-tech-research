"""STAND-IN, WRITTEN FOR THIS LAB. NOT ORNL CODE.

ORNL's helpers.py (695a24e) imports `signal_based_preprocess_functions` from an
unpublished internal path and calls only `capture_to_mv_signal_timeseries`.
This module reimplements that function from the rule the reader inferred in
deep-dives/can-online-benchmark/reconstruction.md section 2.2 (choices B1-B4):

  * frames: ROAD signal_extractions, via the prior lab's parse cache
    (<ONLINE_NPZ_DIR>/<name>.npz, keys t_<id>, v_<id>, c_<id>; c is 1-based
    Signal_j, so the tuple index is j-1, choice B13);
  * keep an ID if median inter-frame gap < 1/f + 0.005 s and at least one of its
    decoded signals is not constant (both over the capture or crop);
  * grid arange(0, ceil(T_end), 1/f), T_end = last frame time of any ID;
  * zero-order hold (last frame at or before t; first frame backfills t=0),
    or linear interpolation when ONLINE_INTERP=linear (sensitivity B3).

`cap` is either a parse-cache name, or a crop spec "src|t0|t1|grid_end":
frames with t0 <= t < t1 decide the ID filter, time is re-zeroed at t0, the
grid is arange(0, grid_end, 1/f), and the hold may start from the last frame
before t0 (the bus state carried into the crop). `dbc_path` is ignored.
"""
import os
from collections import OrderedDict

import numpy as np

NPZ_DIR = os.environ.get("ONLINE_NPZ_DIR", "")
INTERP = os.environ.get("ONLINE_INTERP", "hold")
_SRC = OrderedDict()      # src -> (npz handle, {aid: times}, {aid: values}), small LRU
_SRC_MAX = 2
_OUT = OrderedDict()      # (cap, f, interp) -> result, small LRU
_OUT_MAX = 6


def _source(src):
    if src not in _SRC:
        z = np.load(os.path.join(NPZ_DIR, src + ".npz"))
        times = {int(k[2:]): z[k] for k in z.files if k.startswith("t_")}
        _SRC[src] = (z, times, {})
        while len(_SRC) > _SRC_MAX:
            _SRC.popitem(last=False)
    _SRC.move_to_end(src)
    return _SRC[src]


def _values(src, aid):
    z, _, vals = _source(src)
    if aid not in vals:
        vals[aid] = (z[f"v_{aid}"], z[f"c_{aid}"])
    return vals[aid]


def _build(cap, f):
    parts = cap.split("|")
    src = parts[0]
    _, times, _ = _source(src)
    if len(parts) == 1:
        t0, t1 = 0.0, np.inf
        grid_end = np.ceil(max(float(t[-1]) for t in times.values()))
    else:
        t0, t1, grid_end = float(parts[1]), float(parts[2]), float(parts[3])
    grid = np.arange(0, grid_end, 1 / f)
    max_dt = 1 / f + .005
    cols, tups = [], []
    for aid in sorted(times):
        t = times[aid]
        lo, hi = np.searchsorted(t, t0, "left"), np.searchsorted(t, t1, "left")
        if hi - lo < 2 or not np.median(np.diff(t[lo:hi])) < max_dt:
            continue
        v, c = _values(src, aid)
        vin = v[lo:hi]
        if not np.any(np.nanmax(vin, axis=0) != np.nanmin(vin, axis=0)):
            continue
        first = max(lo - 1, 0)          # carry the bus state into a crop
        tt, vv = t[first:hi] - t0, v[first:hi]
        if INTERP == "linear":
            block = np.column_stack([np.interp(grid, tt, vv[:, j]) for j in range(vv.shape[1])])
        else:
            idx = np.searchsorted(tt, grid, "right") - 1
            block = vv[np.clip(idx, 0, None)]
        cols.append(block)
        tups += [(aid, int(j) - 1) for j in c]
    arr = np.hstack(cols) if cols else np.zeros((len(grid), 0))
    return arr, grid, tups


def capture_to_mv_signal_timeseries(cap, dbc_path=None, min_hz_msgs=10):
    key = (cap, float(min_hz_msgs), INTERP)
    if key not in _OUT:
        _OUT[key] = _build(cap, float(min_hz_msgs))
        while len(_OUT) > _OUT_MAX:
            _OUT.popitem(last=False)
    arr, grid, tups = _OUT[key]
    return arr.copy(), grid.copy(), list(tups)
