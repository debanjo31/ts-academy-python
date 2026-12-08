"""
07 - Dictionaries
=================
Run it:   python3 scripts/07_dictionaries.py

What you will learn
  - Key-value pairs: creating, reading, adding, updating, deleting
  - get(), keys(), values(), items(), pop(), update()
  - Looping over a dictionary
  - Nested dictionaries and the counting pattern
"""

# A dictionary stores LABELLED values as key: value pairs, written with { }.
# Use a list when order and position matter. Use a dictionary when you want to
# look something up by name.

# ---------------------------------------------------------------------------
# 1. Creating and reading
# ---------------------------------------------------------------------------
print("--- 1. create and read ---")
server = {
    "name": "web-01",
    "env": "prod",
    "cpu": 72.5,
    "running": True,
}
print(server)
print(server["name"])            # web-01
print(server["cpu"])             # 72.5
print(len(server))               # 4   (number of pairs)

empty = {}                       # an empty dictionary
also_empty = dict()

# server["owner"] would raise KeyError because that key does not exist.

# ---------------------------------------------------------------------------
# 2. get(): the safe way to read
# ---------------------------------------------------------------------------
print("--- 2. get ---")
print(server.get("name"))                    # web-01
print(server.get("owner"))                   # None   (no error)
print(server.get("owner", "unassigned"))     # unassigned   (your own default)

# ---------------------------------------------------------------------------
# 3. Adding and updating (the same syntax does both)
# ---------------------------------------------------------------------------
print("--- 3. add and update ---")
server["status"] = "running"         # key is new -> added
server["cpu"] = 91.0                 # key exists -> value replaced
print(server)

server.update({"owner": "platform", "region": "eu-west-1"})   # several at once
print(server)

# setdefault: add the key ONLY if it is missing
server.setdefault("tier", "gold")
server.setdefault("env", "dev")      # env exists already, so nothing changes
print(server["tier"], server["env"])

# ---------------------------------------------------------------------------
# 4. Checking for keys
# ---------------------------------------------------------------------------
print("--- 4. membership ---")
print("name" in server)              # True   (in checks KEYS, not values)
print("memory" in server)            # False
print("prod" in server)              # False  (prod is a value, not a key)
print("prod" in server.values())     # True

# ---------------------------------------------------------------------------
# 5. Removing
# ---------------------------------------------------------------------------
print("--- 5. removing ---")
del server["region"]                 # delete a key (KeyError if missing)
removed = server.pop("tier")         # remove and return the value
print("removed:", removed)
print(server.pop("nothing", "n/a"))  # pop with a default never raises an error
print(server)

# ---------------------------------------------------------------------------
# 6. keys(), values(), items()
# ---------------------------------------------------------------------------
print("--- 6. keys, values, items ---")
limits = {"cpu": 80, "memory": 75, "disk": 90}
print(list(limits.keys()))           # ['cpu', 'memory', 'disk']
print(list(limits.values()))         # [80, 75, 90]
print(list(limits.items()))          # [('cpu', 80), ('memory', 75), ('disk', 90)]

# ---------------------------------------------------------------------------
# 7. Looping
# ---------------------------------------------------------------------------
print("--- 7. looping ---")
for key in limits:                   # looping a dict gives the KEYS
    print(key)

for key, value in limits.items():    # the usual way: key AND value
    print(f"{key} limit is {value}%")

for value in limits.values():
    print(value)

# ---------------------------------------------------------------------------
# 8. Nested dictionaries (dictionary inside a dictionary)
# ---------------------------------------------------------------------------
print("--- 8. nested ---")
inventory = {
    "web-01": {"env": "prod", "cpu": 91, "tags": {"owner": "platform"}},
    "db-01": {"env": "prod", "cpu": 45, "tags": {"owner": "data"}},
}
print(inventory["web-01"]["cpu"])                # 91
print(inventory["db-01"]["tags"]["owner"])       # data
inventory["web-01"]["cpu"] = 95                  # update a nested value
inventory["cache-01"] = {"env": "prod", "cpu": 83, "tags": {}}   # add a new entry

for name, details in inventory.items():
    owner = details["tags"].get("owner", "none")
    print(f"{name}: env={details['env']} cpu={details['cpu']} owner={owner}")

# ---------------------------------------------------------------------------
# 9. The counting pattern (very common in real scripts)
# ---------------------------------------------------------------------------
print("--- 9. counting ---")
statuses = ["running", "running", "stopped", "running", "stopped"]
counts = {}
for status in statuses:
    counts[status] = counts.get(status, 0) + 1   # start at 0, then add 1
print(counts)                                    # {'running': 3, 'stopped': 2}

# ---------------------------------------------------------------------------
# 10. Copying and merging
# ---------------------------------------------------------------------------
print("--- 10. copy and merge ---")
defaults = {"retries": 3, "timeout": 30}
custom = {"timeout": 60}
merged = defaults | custom           # Python 3.9+: right side wins on clashes
print(merged)                        # {'retries': 3, 'timeout': 60}
backup = defaults.copy()             # independent copy (same warning as lists)

# ---------------------------------------------------------------------------
# 11. Dictionary comprehension
# ---------------------------------------------------------------------------
print("--- 11. comprehension ---")
squares = {n: n * n for n in range(1, 6)}
print(squares)
cpu_by_server = {"web-01": 91, "db-01": 45, "web-02": 78}
busy = {name: cpu for name, cpu in cpu_by_server.items() if cpu >= 75}
print(busy)

# ---------------------------------------------------------------------------
# 12. Keys must be unchangeable (strings, numbers, tuples), values can be anything
# ---------------------------------------------------------------------------
print("--- 12. key rules ---")
ports = {80: "http", 443: "https", 22: "ssh"}    # numbers can be keys
print(ports[443])
print("Next: 08_lists_of_dictionaries.py")
