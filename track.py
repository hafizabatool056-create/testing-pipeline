# Step 3 of the pipeline: read promptfoo results, compute pass rate per version, append to results.csv
import json, sys, csv, os, datetime
from collections import defaultdict
src = sys.argv[1]; run = sys.argv[2] if len(sys.argv) > 2 else "run"
data = json.load(open(src))
rows = data["results"]["results"] if "results" in data and isinstance(data["results"], dict) else data["results"]
tot = defaultdict(int); ok = defaultdict(int); cat = defaultdict(lambda: [0, 0]); fails = []
for r in rows:
    ver = ((r.get("prompt") or {}).get("label") or r.get("promptId", "?")).split(":")[0]
    desc = (r.get("testCase") or {}).get("description") or (r.get("description") or "?")
    c = desc.split("-")[0]
    tot[ver] += 1; cat[(ver, c)][1] += 1
    if r.get("success"): ok[ver] += 1; cat[(ver, c)][0] += 1
    else: fails.append((ver, desc))
new = not os.path.exists("results.csv")
with open("results.csv", "a", newline="") as f:
    w = csv.writer(f)
    if new: w.writerow(["date", "run", "version", "passed", "total", "pass_rate_percent"])
    for v in sorted(tot):
        w.writerow([datetime.date.today().isoformat(), run, v, ok[v], tot[v], round(100 * ok[v] / tot[v], 1)])
print("\n=== PASS RATE BY VERSION ===")
for v in sorted(tot): print(f"{v}: {ok[v]}/{tot[v]} = {100*ok[v]/tot[v]:.1f}%")
print("\n=== BY CATEGORY (passed/total) ===")
for (v, c), (p, t) in sorted(cat.items()): print(f"{v:3} {c:8} {p}/{t}")
print("\nFailed tests:", ", ".join(f"{v}:{d}" for v, d in fails) or "none")
print("\nSaved to results.csv")
