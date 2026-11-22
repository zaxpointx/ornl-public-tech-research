"""Extract ORNL's stored per-method, per-attack grid statistics from the metrics
notebook at 695a24e (parsed as JSON, never executed). Ours, not ORNL code.
These outputs match the paper's Table 2 (reconstruction.md section 3).
Locations in the notebook print as (offset, window); stored here as [w, o]."""
import json
import re
import sys

nb_path, out = sys.argv[1:3]
nb = json.load(open(nb_path))
ref, label = {}, None
for i, c in enumerate(nb["cells"]):
    if c["cell_type"] != "code":
        continue
    src = "".join(c["source"])
    m = re.match(r'method = "(\w+)"\s*attack = "(\w+)"', src.replace("\n", " "))
    if m:
        label = m.groups()
        continue
    for o in c.get("outputs", []):
        t = "".join(o.get("text", []))
        if "mean:" in t and label:
            g = lambda k: float(re.search(rf"{k}:\s+([-\d.e]+)", t).group(1))  # noqa: E731
            loc = lambda k: [int(x) for x in re.search(rf"{k}:\s+[-\d.e]+ \('(\d+)', '(\d+)'\)", t).groups()][::-1]  # noqa: E731
            ref.setdefault(label[0], {})[label[1]] = dict(
                mean=g("mean"), std=g("std"), median=g("median"), min=g("min"), min_at=loc("min"),
                max=g("max"), max_at=loc("max"), cell=i)
json.dump(dict(source=nb_path + " @695a24e", note="min_at/max_at as [window, offset]", ref=ref), open(out, "w"), indent=1)
print({m: sorted(v) for m, v in ref.items()})
