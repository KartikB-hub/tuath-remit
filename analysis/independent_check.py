"""
independent_check.py  --  recomputes the hidden figure from the RAW rows with Python's
csv and statistics modules only (no pandas, no numpy, no code shared with analysis.py),
then compares with summary.json. Synthetic data, fictitious firm.
Run: python analysis/independent_check.py
"""
import csv, json, statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
groups = {}
with open(ROOT / "data" / "support_contacts.csv", newline="") as f:
    for row in csv.DictReader(f):
        if row["final_case_type"] not in ("scam_report", "unauthorised_payment"):
            continue
        if row["language"] == "en":
            g = "English"
        elif row["translation_route"] == "machine_translation":
            g = "Other language, machine translated"
        else:
            g = "Other language, native speaker"
        groups.setdefault((g, row["shift"]), []).append(float(row["minutes_to_freeze"]))

summary = json.loads((ROOT / "summary.json").read_text())["hidden_figure"]["by_group_shift"]
ok = True
print(f"{'group':38s} {'shift':8s} {'n':>5s} {'raw median':>11s} {'summary':>8s}  match")
for (g, s), vals in sorted(groups.items()):
    med = round(statistics.median(vals), 1)
    exp = summary[g][s]["median"]
    match = abs(med - exp) < 0.05 and len(vals) == summary[g][s]["n"]
    ok &= match
    print(f"{g:38s} {s:8s} {len(vals):5d} {med:11.1f} {exp:8.1f}  {'YES' if match else 'NO'}")
print("ALL MATCH" if ok else "MISMATCH FOUND")
