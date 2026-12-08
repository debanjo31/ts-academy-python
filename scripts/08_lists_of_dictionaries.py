"""
08 - Lists of Dictionaries
==========================
Run it:   python3 scripts/08_lists_of_dictionaries.py

What you will learn
  - The shape of most real data: a list of records
  - Looping, filtering, finding, counting and sorting records
  - Choosing between a list, a dictionary and a list of dictionaries
"""

# Real data (JSON files, API responses, spreadsheets) is usually a LIST of
# DICTIONARIES: one dictionary per record, all with the same keys.

servers = [
    {"name": "web-01", "env": "prod", "status": "running", "cpu": 91},
    {"name": "web-02", "env": "prod", "status": "running", "cpu": 78},
    {"name": "web-03", "env": "dev", "status": "running", "cpu": 12},
    {"name": "db-01", "env": "prod", "status": "running", "cpu": 45},
    {"name": "db-02", "env": "staging", "status": "stopped", "cpu": 0},
    {"name": "cache-01", "env": "prod", "status": "running", "cpu": 83},
]

# ---------------------------------------------------------------------------
# 1. Reading values
# ---------------------------------------------------------------------------
print("--- 1. reading ---")
print(servers[0])                    # the first record (a dictionary)
print(servers[0]["name"])            # web-01
print(servers[-1]["env"])            # prod   (last record)
print(len(servers))                  # 6 records

# ---------------------------------------------------------------------------
# 2. Looping over records
# ---------------------------------------------------------------------------
print("--- 2. looping ---")
for server in servers:
    print(f"{server['name']:<10} {server['env']:<8} {server['cpu']}%")

# ---------------------------------------------------------------------------
# 3. Filtering: keep only the records you want
# ---------------------------------------------------------------------------
print("--- 3. filtering ---")
busy = []
for server in servers:
    if server["cpu"] >= 80:
        busy.append(server["name"])
print("Busy servers:", busy)

# The same thing as a list comprehension
prod = [s["name"] for s in servers if s["env"] == "prod"]
print("Prod servers:", prod)

stopped = [s for s in servers if s["status"] == "stopped"]   # keep whole records
print("Stopped:", stopped)

# ---------------------------------------------------------------------------
# 4. Finding ONE record
# ---------------------------------------------------------------------------
print("--- 4. finding one ---")
wanted = "db-01"
found = None
for server in servers:
    if server["name"] == wanted:
        found = server
        break                        # stop as soon as we find it
if found:
    print("Found:", found)
else:
    print("Not found")

# ---------------------------------------------------------------------------
# 5. Counting and totals
# ---------------------------------------------------------------------------
print("--- 5. counting and totals ---")
by_env = {}
for server in servers:
    env = server["env"]
    by_env[env] = by_env.get(env, 0) + 1
print("Servers per environment:", by_env)

total_cpu = sum(s["cpu"] for s in servers)
running = [s for s in servers if s["status"] == "running"]
average_cpu = sum(s["cpu"] for s in running) / len(running)
print(f"Total CPU: {total_cpu}, average of running servers: {average_cpu:.1f}%")

# ---------------------------------------------------------------------------
# 6. Sorting records by a key
# ---------------------------------------------------------------------------
print("--- 6. sorting ---")
# key= tells sorted() WHAT to compare. lambda is a tiny one-line function:
#   lambda s: s["cpu"]   means   "given a server s, use its cpu value"
by_cpu = sorted(servers, key=lambda s: s["cpu"], reverse=True)
for server in by_cpu[:3]:
    print(server["name"], server["cpu"])

by_name = sorted(servers, key=lambda s: s["name"])
print([s["name"] for s in by_name])

# ---------------------------------------------------------------------------
# 7. Adding, updating and removing records
# ---------------------------------------------------------------------------
print("--- 7. changing the data ---")
servers.append({"name": "batch-01", "env": "dev", "status": "stopped", "cpu": 0})
for server in servers:
    if server["name"] == "web-03":
        server["status"] = "stopped"           # update a record in place
servers = [s for s in servers if s["name"] != "db-02"]   # remove by rebuilding
print([s["name"] for s in servers])

# ---------------------------------------------------------------------------
# 8. Grouping: a dictionary of lists
# ---------------------------------------------------------------------------
print("--- 8. grouping ---")
groups = {}
for server in servers:
    groups.setdefault(server["env"], []).append(server["name"])
print(groups)

# ---------------------------------------------------------------------------
# 9. Mini report: put it all together
# ---------------------------------------------------------------------------
print("--- 9. mini report ---")
print(f"Servers : {len(servers)}")
print(f"Running : {len([s for s in servers if s['status'] == 'running'])}")
print(f"Stopped : {len([s for s in servers if s['status'] == 'stopped'])}")

# ---------------------------------------------------------------------------
# Which structure should I use?
#   list              -> ordered group of similar items          ["web-01", "db-01"]
#   dictionary        -> labelled facts about ONE thing          {"name": ..., "cpu": ...}
#   list of dicts     -> MANY records of the same shape          [{...}, {...}]
#   dict of dicts     -> records you look up quickly by a key    {"web-01": {...}}
# ---------------------------------------------------------------------------
print("Next: 09_conditionals.py")
