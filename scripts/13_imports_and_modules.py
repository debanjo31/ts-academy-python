"""
13 - Imports and Modules
========================
Run it:   python3 scripts/13_imports_and_modules.py

What you will learn
  - import, from ... import, and aliases
  - Useful standard library modules: math, random, datetime, os, sys, pathlib
  - Importing your OWN module (server_utils.py)
  - What __name__ == "__main__" means
"""

# A MODULE is a .py file. The STANDARD LIBRARY is the set of modules that
# ships with Python ("batteries included"). import brings code into your script.

# ---------------------------------------------------------------------------
# 1. Three ways to import
# ---------------------------------------------------------------------------
print("--- 1. ways to import ---")
import math                          # whole module: use math.something
from math import ceil, floor         # specific names: use them directly
import datetime as dt                # alias: a shorter name

print(math.sqrt(16))                 # 4.0
print(ceil(2.1), floor(2.9))         # 3 2
print(dt.date(2026, 12, 8))

# Convention: put imports at the TOP of the file. They are here so each
# section of the lesson is self-contained.

# ---------------------------------------------------------------------------
# 2. math
# ---------------------------------------------------------------------------
print("--- 2. math ---")
print(math.pi)
print(math.pow(2, 8))
print(math.ceil(7 / 2))              # round UP: handy for counting pages/batches
print(math.floor(7 / 2))             # round DOWN
print(math.isclose(0.1 + 0.2, 0.3))  # the right way to compare floats

# ---------------------------------------------------------------------------
# 3. random
# ---------------------------------------------------------------------------
print("--- 3. random ---")
import random

random.seed(42)                      # same seed = same "random" numbers (repeatable)
print(random.randint(1, 10))         # a whole number from 1 to 10 inclusive
print(random.choice(["web-01", "web-02", "db-01"]))
servers = ["web-01", "web-02", "db-01", "cache-01"]
random.shuffle(servers)              # shuffles IN PLACE
print(servers)
print(random.sample(servers, 2))     # 2 different random items

# ---------------------------------------------------------------------------
# 4. datetime
# ---------------------------------------------------------------------------
print("--- 4. datetime ---")
from datetime import datetime, timedelta

now = datetime.now()
print(now.year, now.month, now.day)
print(now.strftime("%Y-%m-%d %H:%M"))        # format a date as text
tomorrow = now + timedelta(days=1)
print("Tomorrow:", tomorrow.strftime("%Y-%m-%d"))

log_time = datetime.strptime("2026-11-20 14:30:00", "%Y-%m-%d %H:%M:%S")   # text -> datetime
print(log_time, "is a", log_time.strftime("%A"))
print("Hours between:", (datetime(2026, 11, 21) - log_time).total_seconds() / 3600)

# ---------------------------------------------------------------------------
# 5. os and sys: talking to the system
# ---------------------------------------------------------------------------
print("--- 5. os and sys ---")
import os
import sys

print("Current folder:", os.getcwd())
print("Home folder   :", os.path.expanduser("~"))
print("HOME variable :", os.environ.get("HOME") or os.environ.get("USERPROFILE"))
print("Python version:", sys.version.split()[0])
print("Python path   :", sys.executable)
print("Platform      :", sys.platform)

# ---------------------------------------------------------------------------
# 6. pathlib: modern file paths that work on Windows, macOS and Linux
# ---------------------------------------------------------------------------
print("--- 6. pathlib ---")
from pathlib import Path

this_file = Path(__file__)           # path of THIS script
print(this_file.name)                # 13_imports_and_modules.py
print(this_file.suffix)              # .py
print(this_file.parent.name)         # scripts
data_file = this_file.parent.parent / "data" / "servers.json"   # / joins path parts
print(data_file.exists())            # True if the file is there

# ---------------------------------------------------------------------------
# 7. Importing OUR OWN module: scripts/server_utils.py
# ---------------------------------------------------------------------------
print("--- 7. our own module ---")
import server_utils                  # Python finds it because it is in the same folder
from server_utils import percent, cpu_label

print(server_utils.APP_NAME)
print(percent(45, 60))               # 75.0
print(cpu_label(85))                 # WARNING
inventory = [{"name": "web-01", "cpu": 91}, {"name": "db-01", "cpu": 45}]
print(server_utils.busy_servers(inventory))

# ---------------------------------------------------------------------------
# 8. __name__ == "__main__"
# ---------------------------------------------------------------------------
print("--- 8. __name__ ---")
# Every module has a __name__.
#   - When you RUN a file directly, its __name__ is "__main__"
#   - When you IMPORT it, its __name__ is the module name
print("This file's __name__ is:", __name__)
print("server_utils' __name__ is:", server_utils.__name__)
# That is why the demo code inside server_utils did not run when we imported it.

# ---------------------------------------------------------------------------
# 9. Exploring a module
# ---------------------------------------------------------------------------
print("--- 9. exploring ---")
print([name for name in dir(math) if not name.startswith("_")][:8])   # what is inside?
# help(math.sqrt)                    # uncomment to read the built-in docs

# ---------------------------------------------------------------------------
# 10. What if the module does not exist?
# ---------------------------------------------------------------------------
print("--- 10. missing modules ---")
try:
    import some_package_that_is_not_installed
except ModuleNotFoundError as error:
    print("Import failed:", error)
    print("Fix: pip install <package>, or check you are in the right virtual environment")
print("Next: 14_files.py")
