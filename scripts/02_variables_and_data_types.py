"""
02 - Variables and Data Types
=============================
Run it:   python3 scripts/02_variables_and_data_types.py

What you will learn
  - What a variable is and how to name one
  - The core types: str, int, float, bool and None
  - Checking and converting types
  - Truthy and falsy values
"""

# ---------------------------------------------------------------------------
# 1. A variable is a NAME that points to a VALUE
# ---------------------------------------------------------------------------
print("--- 1. variables ---")
server_name = "web-01"       # str   (text)
port = 8080                  # int   (whole number)
cpu_usage = 72.5             # float (decimal number)
is_running = True            # bool  (True or False)
owner = None                 # None  (means "no value yet")

print(server_name, port, cpu_usage, is_running, owner)

# Python decides the type from the value. No type declaration is needed.
# A variable can be reassigned, even to a different type (but avoid that).
port = 9090
print("New port:", port)

# ---------------------------------------------------------------------------
# 2. type() tells you what kind of value you have
# ---------------------------------------------------------------------------
print("--- 2. type() ---")
print(type(server_name))     # <class 'str'>
print(type(port))            # <class 'int'>
print(type(cpu_usage))       # <class 'float'>
print(type(is_running))      # <class 'bool'>
print(type(owner))           # <class 'NoneType'>

# isinstance() answers a yes/no question about the type
print(isinstance(port, int))          # True
print(isinstance(port, str))          # False

# ---------------------------------------------------------------------------
# 3. Naming rules
# ---------------------------------------------------------------------------
print("--- 3. naming ---")
# - Start with a letter or underscore, then letters, digits, underscores
# - Names are case-sensitive: port and Port are different variables
# - Use snake_case: server_name, max_retries, cpu_limit
# - Do not reuse built-in names like list, str, type, input
# - Reserved words (if, for, class, def, ...) cannot be used as names
max_retries = 3              # good
MAX_RETRIES = 5              # CONSTANT by convention: ALL_CAPS means "do not change"
Port = 1                     # a different variable from port!
print(max_retries, MAX_RETRIES, port, Port)

# Bad names (uncomment to see the errors):
#   2servers = 5        # cannot start with a digit
#   my-server = "x"     # a hyphen is not allowed
#   class = "x"         # reserved word

# ---------------------------------------------------------------------------
# 4. Several assignments at once
# ---------------------------------------------------------------------------
print("--- 4. multiple assignment ---")
x = y = z = 0                      # same value for all three
host, env, count = "db-01", "prod", 3   # three values, three names
print(x, y, z)
print(host, env, count)

# Swap two variables without a temporary variable
first, second = "blue", "green"
first, second = second, first
print(first, second)

# ---------------------------------------------------------------------------
# 5. Converting between types
# ---------------------------------------------------------------------------
print("--- 5. converting types ---")
print(int("42"))             # text -> int           42
print(int(3.9))              # float -> int          3   (cuts off, does not round)
print(float("2.5"))          # text -> float         2.5
print(float(10))             # int -> float          10.0
print(str(8080))             # int -> text           '8080'
print(bool(0), bool(1))      # False True

# Text and numbers cannot be mixed with +
# print("Port: " + 8080)     # TypeError. Fix: "Port: " + str(8080)
print("Port: " + str(8080))

# ---------------------------------------------------------------------------
# 6. Truthy and falsy: every value can be treated as True or False
# ---------------------------------------------------------------------------
print("--- 6. truthy and falsy ---")
# Falsy: 0, 0.0, "", None, False, and empty collections ([], {}, ())
# Everything else is truthy.
for value in [0, 1, "", "text", None, [], [1, 2], {}, {"a": 1}]:
    print(repr(value).ljust(10), "->", bool(value))

# ---------------------------------------------------------------------------
# 7. Practise: a small server record using only variables
# ---------------------------------------------------------------------------
print("--- 7. practise ---")
name = "cache-01"
env = "prod"
cpu = 83
alerting = cpu > 80          # a comparison gives a bool
print(name, env, cpu, alerting)
print("Next: 03_strings.py")
