import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "billing.csv"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

# CSV (comma-separated values) is plain-text table data: spreadsheets, billing
# exports, reports. The first line is usually the HEADER with column names.

# ---------------------------------------------------------------------------
# 1. The simple reader: each row is a LIST
# ---------------------------------------------------------------------------
print("--- 1. csv.reader ---")
with open(DATA_FILE, newline="") as file:        # newline="" is recommended for csv files
    reader = csv.reader(file)
    for row in reader:
        print(row)                                # ['platform', 'compute', '2026-10', ...]
        if reader.line_num == 3:                  # only show the first few rows
            break

# ---------------------------------------------------------------------------
# 2. DictReader: each row is a DICTIONARY (header names become keys)
# ---------------------------------------------------------------------------
print("--- 2. csv.DictReader ---")
with open(DATA_FILE, newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["team"], row["service"], row["cost"])

# ---------------------------------------------------------------------------
# 3. EVERY value is text, so convert numbers yourself
# ---------------------------------------------------------------------------
print("--- 3. convert to numbers ---")
with open(DATA_FILE, newline="") as file:
    rows = list(csv.DictReader(file))            # load all rows into a list of dicts

print(type(rows[0]["cost"]))                     # <class 'str'>
for row in rows:
    row["cost"] = float(row["cost"])             # text -> float
    row["budget"] = float(row["budget"])
print(type(rows[0]["cost"]))                     # <class 'float'>
print(len(rows), "rows loaded")

# ---------------------------------------------------------------------------
# 4. Totals
# ---------------------------------------------------------------------------
print("--- 4. totals ---")
total_cost = sum(row["cost"] for row in rows)
total_budget = sum(row["budget"] for row in rows)
print(f"Total cost  : ${total_cost:,.2f}")
print(f"Total budget: ${total_budget:,.2f}")

# ---------------------------------------------------------------------------
# 5. Grouping by a column
# ---------------------------------------------------------------------------
print("--- 5. cost per team ---")
cost_by_team = {}
for row in rows:
    team = row["team"]
    cost_by_team[team] = cost_by_team.get(team, 0) + row["cost"]

for team, cost in sorted(cost_by_team.items()):
    print(f"{team:<10} ${cost:>9,.2f}")

# ---------------------------------------------------------------------------
# 6. Finding rows over budget
# ---------------------------------------------------------------------------
print("--- 6. over budget ---")
over = [row for row in rows if row["cost"] > row["budget"]]
for row in over:
    extra = row["cost"] - row["budget"]
    print(f"{row['team']}/{row['service']} is ${extra:,.2f} over budget")

# ---------------------------------------------------------------------------
# 7. Most expensive rows
# ---------------------------------------------------------------------------
print("--- 7. top 3 ---")
top = sorted(rows, key=lambda r: r["cost"], reverse=True)[:3]
for row in top:
    print(f"{row['team']}/{row['service']}: ${row['cost']:,.2f}")

# ---------------------------------------------------------------------------
# 8. Writing a CSV with DictWriter
# ---------------------------------------------------------------------------
print("--- 8. csv.DictWriter ---")
report = []
for team, cost in sorted(cost_by_team.items()):
    report.append({"team": team, "total_cost": round(cost, 2)})

report_file = OUTPUT_DIR / "team_costs.csv"
with open(report_file, "w", newline="") as file:     # newline="" avoids blank lines on Windows
    writer = csv.DictWriter(file, fieldnames=["team", "total_cost"])
    writer.writeheader()                             # write the header row
    writer.writerows(report)                         # write every dictionary as a row
print("Saved", report_file.name)
print(report_file.read_text())

# ---------------------------------------------------------------------------
# 9. Writing plain rows with csv.writer
# ---------------------------------------------------------------------------
print("--- 9. csv.writer ---")
simple_file = OUTPUT_DIR / "simple.csv"
with open(simple_file, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "status"])
    writer.writerow(["web-01", "running"])
    writer.writerow(["db-01", "stopped"])
print(simple_file.read_text())

# ---------------------------------------------------------------------------
# 10. CSV to JSON in a few lines (combining skills)
# ---------------------------------------------------------------------------
print("--- 10. csv to json ---")
import json

json_file = OUTPUT_DIR / "billing.json"
with open(json_file, "w") as file:
    json.dump(rows, file, indent=2)
print("Converted", len(rows), "rows ->", json_file.name)
print("Next: 17_virtual_envs_and_packages.py")
