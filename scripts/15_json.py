import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "servers.json"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

# JSON (JavaScript Object Notation) is the standard text format for data
# exchange: APIs, config files, cloud tools (IAM policies, CloudFormation,
# Terraform state...). It looks almost exactly like Python lists and dicts.
#
#   JSON            Python
#   object { }      dict
#   array [ ]       list
#   string          str
#   number          int / float
#   true / false    True / False
#   null            None

# ---------------------------------------------------------------------------
# 1. Python <-> JSON text (strings)
# ---------------------------------------------------------------------------
print("--- 1. dumps and loads ---")
server = {"name": "web-01", "cpu": 72.5, "running": True, "owner": None, "tags": ["web", "prod"]}

text = json.dumps(server)            # Python -> JSON text ("s" = string)
print(text)
print(type(text))
print(json.dumps(server, indent=2))  # indent makes it readable

back = json.loads(text)              # JSON text -> Python
print(back["tags"], type(back))

# Note how True became true and None became null in the JSON text.

# ---------------------------------------------------------------------------
# 2. Reading a JSON file
# ---------------------------------------------------------------------------
print("--- 2. json.load ---")
with open(DATA_FILE) as file:
    servers = json.load(file)        # file -> Python

print(type(servers))                 # <class 'list'>
print(len(servers), "servers")
print(servers[0])
print(servers[0]["name"])
print(servers[0]["tags"]["owner"])   # nested: dict inside dict

# ---------------------------------------------------------------------------
# 3. Walking through the data
# ---------------------------------------------------------------------------
print("--- 3. loop ---")
for server in servers:
    print(f"{server['name']:<10} {server['env']:<8} {server['status']:<8} {server['cpu']}%")

# ---------------------------------------------------------------------------
# 4. Missing keys: use get()
# ---------------------------------------------------------------------------
print("--- 4. missing tags ---")
# Some servers have no "owner" tag, so server["tags"]["owner"] would crash.
for server in servers:
    owner = server["tags"].get("owner", "MISSING")
    if owner == "MISSING":
        print(f"{server['name']} has no owner tag")

# ---------------------------------------------------------------------------
# 5. Filtering
# ---------------------------------------------------------------------------
print("--- 5. filtering ---")
prod = [s for s in servers if s["env"] == "prod"]
print("Prod:", [s["name"] for s in prod])
high_cpu = [s["name"] for s in servers if s["cpu"] >= 80]
print("High CPU (80%+):", high_cpu)

# ---------------------------------------------------------------------------
# 6. Summarising
# ---------------------------------------------------------------------------
print("--- 6. summary ---")
counts = {}
for server in servers:
    status = server["status"]
    counts[status] = counts.get(status, 0) + 1
print(counts)                        # {'running': 5, 'stopped': 2}

summary = {
    "total": len(servers),
    "running": counts.get("running", 0),
    "stopped": counts.get("stopped", 0),
    "high_cpu": high_cpu,
}

# ---------------------------------------------------------------------------
# 7. Writing a JSON file
# ---------------------------------------------------------------------------
print("--- 7. json.dump ---")
report_file = OUTPUT_DIR / "summary.json"
with open(report_file, "w") as file:
    json.dump(summary, file, indent=2)         # Python -> file
print("Saved", report_file.name)
print(report_file.read_text())

# ---------------------------------------------------------------------------
# 8. Modifying data and saving a new file
# ---------------------------------------------------------------------------
print("--- 8. modify and save ---")
for server in servers:
    server["tags"].setdefault("owner", "unassigned")   # fill in missing owners
updated_file = OUTPUT_DIR / "servers_updated.json"
with open(updated_file, "w") as file:
    json.dump(servers, file, indent=2, sort_keys=True)  # sort_keys orders the keys A-Z
print("Saved", updated_file.name)

# ---------------------------------------------------------------------------
# 9. Handling bad JSON
# ---------------------------------------------------------------------------
print("--- 9. invalid JSON ---")
broken = '{"name": "web-01", "cpu": }'          # missing value
try:
    json.loads(broken)
except json.JSONDecodeError as error:
    print("Invalid JSON:", error)

# JSON is strict: keys need double quotes, no trailing commas, no comments.

# ---------------------------------------------------------------------------
# 10. Round trip check: save then load and compare
# ---------------------------------------------------------------------------
print("--- 10. round trip ---")
with open(updated_file) as file:
    reloaded = json.load(file)
print("Same data after save and load:", reloaded == servers)
print("Next: 16_csv.py")
