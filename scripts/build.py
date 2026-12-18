"""Build data/snow-cover-monthly.csv from the Rutgers Global Snow Lab files in archive/."""
import csv, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A, D = os.path.join(ROOT, "archive"), os.path.join(ROOT, "data")
FILES = [("northern_hemisphere", "moncov.nhland.txt"), ("eurasia", "moncov.eurasia.txt"), ("north_america", "moncov.namgnld.txt")]
vals = {}
for col, name in FILES:
    for line in open(os.path.join(A, name)):
        p = line.split()
        if len(p) == 3:
            vals.setdefault((int(p[0]), int(p[1])), {})[col] = int(p[2])
with open(os.path.join(D, "snow-cover-monthly.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["date", "year", "month"] + [f"{c}_km2" for c, _ in FILES])
    for (y, m), v in sorted(vals.items()):
        w.writerow([f"{y}-{m:02d}-01", y, m] + [v.get(c, "") for c, _ in FILES])
print(len(vals), min(vals), max(vals))

# January (winter) against June (melt season), Northern Hemisphere, for the chart
nh = {k: v["northern_hemisphere"] for k, v in vals.items() if "northern_hemisphere" in v}
with open(os.path.join(D, "january-june.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "january_km2", "june_km2"])
    for y in sorted({y for y, _ in nh}):
        if (y, 1) in nh or (y, 6) in nh:
            w.writerow([y, nh.get((y, 1), ""), nh.get((y, 6), "")])
