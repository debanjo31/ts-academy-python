"""
10 - Loops
==========
Run it:   python3 scripts/10_loops.py

What you will learn
  - for loops, range(), enumerate(), zip()
  - while loops
  - break, continue and loop else
  - Nested loops and common loop patterns
"""

# A loop repeats a block of code.
#   for   -> run once for each item in a collection
#   while -> keep running while a condition stays True

# ---------------------------------------------------------------------------
# 1. for loop over a list
# ---------------------------------------------------------------------------
print("--- 1. for ---")
servers = ["web-01", "web-02", "db-01"]
for server in servers:
    print(f"Checking {server}")

for letter in "cloud":               # strings are loopable too
    print(letter, end=" ")
print()

# ---------------------------------------------------------------------------
# 2. range(): a sequence of numbers
# ---------------------------------------------------------------------------
print("--- 2. range ---")
for number in range(3):              # 0, 1, 2   (stops BEFORE 3)
    print(number)
print(list(range(1, 6)))             # [1, 2, 3, 4, 5]
print(list(range(0, 10, 2)))         # [0, 2, 4, 6, 8]   (step of 2)
print(list(range(5, 0, -1)))         # [5, 4, 3, 2, 1]   (counting down)

# ---------------------------------------------------------------------------
# 3. enumerate(): get the position AND the item
# ---------------------------------------------------------------------------
print("--- 3. enumerate ---")
for index, server in enumerate(servers):
    print(index, server)
for number, server in enumerate(servers, start=1):    # start counting at 1
    print(f"{number}. {server}")

# ---------------------------------------------------------------------------
# 4. zip(): loop over two lists together
# ---------------------------------------------------------------------------
print("--- 4. zip ---")
names = ["web-01", "web-02", "db-01"]
cpus = [91, 78, 45]
for name, cpu in zip(names, cpus):
    print(f"{name}: {cpu}%")

# ---------------------------------------------------------------------------
# 5. Looping over a dictionary
# ---------------------------------------------------------------------------
print("--- 5. dictionaries ---")
limits = {"cpu": 80, "memory": 75, "disk": 90}
for name, limit in limits.items():
    print(f"{name} limit is {limit}%")

# ---------------------------------------------------------------------------
# 6. Building results inside a loop
# ---------------------------------------------------------------------------
print("--- 6. accumulating ---")
total = 0
for value in [10, 20, 30]:
    total += value                   # keep a running total
print("Total:", total)

busy = []
for name, cpu in zip(names, cpus):
    if cpu >= 75:
        busy.append(name)            # collect matching items
print("Busy:", busy)

# ---------------------------------------------------------------------------
# 7. while loop
# ---------------------------------------------------------------------------
print("--- 7. while ---")
attempt = 1
while attempt <= 3:
    print(f"Attempt {attempt}")
    attempt += 1                     # IMPORTANT: change something, or it never stops
print("Done")

# Countdown
seconds = 3
while seconds > 0:
    print(seconds)
    seconds -= 1
print("Liftoff")

# ---------------------------------------------------------------------------
# 8. break and continue
# ---------------------------------------------------------------------------
print("--- 8. break and continue ---")
for number in range(1, 8):
    if number == 3:
        continue                     # skip this item, go to the next one
    if number == 6:
        break                        # leave the loop completely
    print(number)                    # prints 1 2 4 5

# break is perfect for "stop when found"
for server in servers:
    if server.startswith("db"):
        print("First database server:", server)
        break

# ---------------------------------------------------------------------------
# 9. A retry loop with while (a real-world pattern)
# ---------------------------------------------------------------------------
print("--- 9. retry pattern ---")
max_attempts = 5
attempt = 0
connected = False
while attempt < max_attempts and not connected:
    attempt += 1
    print(f"Connecting... attempt {attempt}")
    if attempt == 3:                 # pretend the third try works
        connected = True
print("Connected!" if connected else "Gave up")

# ---------------------------------------------------------------------------
# 10. Loop else: runs only if the loop finished WITHOUT break
# ---------------------------------------------------------------------------
print("--- 10. for ... else ---")
for server in servers:
    if server == "cache-01":
        print("cache-01 exists")
        break
else:
    print("cache-01 was not found")

# ---------------------------------------------------------------------------
# 11. Nested loops
# ---------------------------------------------------------------------------
print("--- 11. nested loops ---")
for env in ["dev", "prod"]:
    for tier in ["web", "db"]:
        print(f"{tier}-{env}")

# Multiplication table
for i in range(1, 4):
    row = ""
    for j in range(1, 4):
        row += f"{i * j:>3}"
    print(row)

# ---------------------------------------------------------------------------
# 12. Scenario: find busy servers in a list of records
# ---------------------------------------------------------------------------
print("--- 12. scenario ---")
inventory = [
    {"name": "web-01", "cpu": 91},
    {"name": "db-01", "cpu": 45},
    {"name": "web-02", "cpu": 78},
]
for server in inventory:
    if server["cpu"] >= 75:
        print(f"{server['name']} is busy: {server['cpu']}%")
print("Next: 11_functions.py")
