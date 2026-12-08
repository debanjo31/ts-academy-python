"""
09 - Conditionals
=================
Run it:   python3 scripts/09_conditionals.py

What you will learn
  - if / elif / else
  - Combining conditions with and, or, not, in
  - Truthiness, None checks, nested ifs and one-line conditions
"""

# A conditional lets the program make a DECISION. Python runs the first block
# whose condition is True, and skips the rest.

# ---------------------------------------------------------------------------
# 1. if / elif / else
# ---------------------------------------------------------------------------
print("--- 1. if, elif, else ---")
cpu = 85
if cpu >= 90:
    print("CRITICAL")
elif cpu >= 70:
    print("WARNING")          # this one runs (85 is not >= 90, but is >= 70)
else:
    print("OK")

# The ORDER matters: put the most specific (strictest) test first.
# Try changing cpu to 95, 75 and 20 and run again.

# ---------------------------------------------------------------------------
# 2. if on its own, and if / else
# ---------------------------------------------------------------------------
print("--- 2. simple forms ---")
status = "stopped"
if status == "stopped":
    print("Start the server")

if status == "running":
    print("Nothing to do")
else:
    print("Server is not running")

# ---------------------------------------------------------------------------
# 3. Combining conditions
# ---------------------------------------------------------------------------
print("--- 3. and, or, not ---")
env = "prod"
cpu = 85
if env == "prod" and cpu > 80:           # BOTH must be true
    print("Alert the on-call engineer")

if env == "dev" or env == "test":        # at least ONE must be true
    print("Low priority")

if not env == "prod":                    # reverses the result
    print("Not production")
else:
    print("Production")

# in is shorter than several ors
if env in ["dev", "test", "staging"]:
    print("Non-production")
else:
    print("Production environment")

if env not in ["dev", "test"]:
    print("Be careful")

# ---------------------------------------------------------------------------
# 4. Checking text
# ---------------------------------------------------------------------------
print("--- 4. text conditions ---")
log_line = "ERROR disk almost full"
if log_line.startswith("ERROR"):
    print("This is an error line")
if "disk" in log_line.lower():
    print("It mentions the disk")

# ---------------------------------------------------------------------------
# 5. Truthiness: empty things are False
# ---------------------------------------------------------------------------
print("--- 5. truthiness ---")
servers = []
if servers:                              # an empty list is falsy
    print("We have servers")
else:
    print("No servers found")

name = ""
if not name:                             # an empty string is falsy
    print("Name is missing")

# ---------------------------------------------------------------------------
# 6. Checking for None (use is / is not)
# ---------------------------------------------------------------------------
print("--- 6. None ---")
owner = None
if owner is None:
    print("No owner assigned")
if owner is not None:
    print("Owner:", owner)

# ---------------------------------------------------------------------------
# 7. Nested conditions
# ---------------------------------------------------------------------------
print("--- 7. nested ---")
server = {"env": "prod", "status": "running", "cpu": 91}
if server["env"] == "prod":
    if server["status"] == "running":
        if server["cpu"] > 90:
            print("Prod server is running hot")
        else:
            print("Prod server is fine")
    else:
        print("Prod server is down")

# The same logic is often easier to read as one line with and:
if server["env"] == "prod" and server["status"] == "running" and server["cpu"] > 90:
    print("Prod server is running hot (single condition)")

# ---------------------------------------------------------------------------
# 8. One-line if (conditional expression)
# ---------------------------------------------------------------------------
print("--- 8. one-line if ---")
cpu = 55
label = "high" if cpu >= 80 else "normal"
print(label)

# ---------------------------------------------------------------------------
# 9. Grading example: several ranges
# ---------------------------------------------------------------------------
print("--- 9. ranges ---")
score = 67
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"
print(f"Score {score} gets grade {grade}")

# ---------------------------------------------------------------------------
# 10. Common mistakes
# ---------------------------------------------------------------------------
# if cpu = 80:        -> SyntaxError (= assigns; use == to compare)
# if cpu > 80          -> SyntaxError (missing the colon)
# if env == "dev" or "test":   -> always True! Write env == "dev" or env == "test"
print("Next: 10_loops.py")
