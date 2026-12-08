"""
11 - Functions
==============
Run it:   python3 scripts/11_functions.py

What you will learn
  - def, parameters, return values
  - Default and keyword arguments
  - print() vs return
  - Local scope, docstrings, returning several values
  - Small real-world helper functions
"""

# A function is a named, reusable block of code. Write it once, call it many times.

# ---------------------------------------------------------------------------
# 1. Defining and calling
# ---------------------------------------------------------------------------
print("--- 1. define and call ---")


def say_hello():                     # no parameters
    print("Hello from a function")


say_hello()                          # call it by name with ( )
say_hello()                          # call it again, no copy-pasting


def greet(name):                     # one parameter
    return f"Hello, {name}"          # return sends a value back to the caller


message = greet("Ada")
print(message)
print(greet("Grace"))

# ---------------------------------------------------------------------------
# 2. Parameters and arguments
# ---------------------------------------------------------------------------
print("--- 2. several parameters ---")


def add(a, b):
    return a + b


print(add(2, 3))                     # arguments are matched by POSITION
print(add(b=10, a=1))                # or by NAME (keyword arguments)

# ---------------------------------------------------------------------------
# 3. Default values
# ---------------------------------------------------------------------------
print("--- 3. defaults ---")


def disk_status(usage, limit=80):    # limit is optional
    if usage >= limit:
        return "WARNING"
    return "OK"


print(disk_status(85))               # uses the default limit of 80
print(disk_status(85, limit=90))     # override it

# Rule: parameters with defaults must come AFTER the ones without.

# ---------------------------------------------------------------------------
# 4. print() vs return  (a very common confusion)
# ---------------------------------------------------------------------------
print("--- 4. print vs return ---")


def show_total(a, b):
    print(a + b)                     # only DISPLAYS the result, gives nothing back


def get_total(a, b):
    return a + b                     # GIVES the result back so you can use it


result = show_total(2, 3)            # prints 5 ...
print(result)                        # ... but result is None
result = get_total(2, 3)
print(result * 2)                    # 10   (we can keep using the value)

# A function with no return statement returns None.

# ---------------------------------------------------------------------------
# 5. Returning several values
# ---------------------------------------------------------------------------
print("--- 5. multiple return values ---")


def min_max(numbers):
    return min(numbers), max(numbers)    # really returns a tuple


lowest, highest = min_max([45, 91, 12, 78])
print(lowest, highest)

# ---------------------------------------------------------------------------
# 6. Scope: variables inside a function stay inside
# ---------------------------------------------------------------------------
print("--- 6. scope ---")
count = 10


def change():
    count = 99                       # a NEW local variable, not the outer one
    print("inside:", count)


change()
print("outside:", count)             # still 10

# Best practice: pass values IN as parameters and send results OUT with return,
# instead of changing outside variables.

# ---------------------------------------------------------------------------
# 7. Docstrings: document what a function does
# ---------------------------------------------------------------------------
print("--- 7. docstrings ---")


def percent(part, total):
    """Return part as a percentage of total, rounded to 1 decimal place."""
    return round(part / total * 100, 1)


print(percent(45, 60))               # 75.0
print(percent.__doc__)               # the docstring is stored on the function
help(percent)                        # prints the docstring nicely

# ---------------------------------------------------------------------------
# 8. Functions that work with data
# ---------------------------------------------------------------------------
print("--- 8. functions with data ---")


def busy_servers(servers, limit=75):
    """Return the names of servers at or above the CPU limit."""
    busy = []
    for server in servers:
        if server["cpu"] >= limit:
            busy.append(server["name"])
    return busy


inventory = [
    {"name": "web-01", "cpu": 91},
    {"name": "db-01", "cpu": 45},
    {"name": "web-02", "cpu": 78},
]
print(busy_servers(inventory))               # ['web-01', 'web-02']
print(busy_servers(inventory, limit=90))     # ['web-01']

# ---------------------------------------------------------------------------
# 9. Functions calling functions
# ---------------------------------------------------------------------------
print("--- 9. composing functions ---")


def cpu_label(cpu):
    if cpu >= 90:
        return "CRITICAL"
    if cpu >= 70:
        return "WARNING"
    return "OK"


def describe(server):
    return f"{server['name']}: {server['cpu']}% ({cpu_label(server['cpu'])})"


for server in inventory:
    print(describe(server))

# ---------------------------------------------------------------------------
# 10. Flexible arguments: *args and **kwargs (preview)
# ---------------------------------------------------------------------------
print("--- 10. *args and **kwargs ---")


def total_of(*numbers):              # collects any number of positional arguments
    return sum(numbers)


def show_tags(**tags):               # collects any number of keyword arguments
    for key, value in tags.items():
        print(f"{key} = {value}")


print(total_of(1, 2, 3, 4))
show_tags(owner="platform", env="prod")

# ---------------------------------------------------------------------------
# 11. Type hints (optional, but they make code easier to read)
# ---------------------------------------------------------------------------
print("--- 11. type hints ---")


def double(number: int) -> int:      # takes an int, returns an int
    return number * 2


print(double(21))

# ---------------------------------------------------------------------------
# 12. Lambda: a tiny one-line function (you saw it when sorting)
# ---------------------------------------------------------------------------
print("--- 12. lambda ---")
square = lambda n: n * n             # same as def square(n): return n * n
print(square(7))
print(sorted(["web-10", "web-2", "web-1"], key=lambda s: len(s)))
print("Next: 12_exceptions.py")
