"""
12 - Exceptions (Error Handling)
================================
Run it:   python3 scripts/12_exceptions.py

What you will learn
  - Reading a traceback
  - try / except / else / finally
  - Catching specific errors, raising your own
  - Retry loops and safe conversion helpers
"""

# When Python cannot continue, it raises an EXCEPTION and the program stops
# with a TRACEBACK. try/except lets you handle the problem and keep going.

# ---------------------------------------------------------------------------
# 1. Reading a traceback (we catch it here so the script keeps running)
# ---------------------------------------------------------------------------
print("--- 1. what an error looks like ---")
# Without try/except, this next line would crash the script with:
#
#   Traceback (most recent call last):
#     File "12_exceptions.py", line 20, in <module>
#       print(servers["db-01"])
#   KeyError: 'db-01'
#
# Read a traceback from the BOTTOM: the last line says the error type and
# message, the lines above say where it happened.
servers = {"web-01": "running"}
try:
    print(servers["db-01"])
except KeyError as error:
    print("Caught a KeyError for the key:", error)

# ---------------------------------------------------------------------------
# 2. Basic try / except
# ---------------------------------------------------------------------------
print("--- 2. try and except ---")
text = "abc"
try:
    count = int(text)                # this fails: abc is not a number
    print("Converted:", count)        # skipped because of the error above
except ValueError:
    print(f"'{text}' is not a number")

print("The script carries on after the error")

# ---------------------------------------------------------------------------
# 3. Common exception types you will meet
# ---------------------------------------------------------------------------
print("--- 3. common exceptions ---")
examples = [
    ("ValueError", lambda: int("abc")),
    ("TypeError", lambda: "port: " + 8080),
    ("KeyError", lambda: {"a": 1}["b"]),
    ("IndexError", lambda: [1, 2, 3][10]),
    ("ZeroDivisionError", lambda: 10 / 0),
    ("NameError", lambda: undefined_variable),          # noqa: F821
    ("FileNotFoundError", lambda: open("no_such_file.txt")),
    ("AttributeError", lambda: "text".append("x")),
]
for expected, action in examples:
    try:
        action()
    except Exception as error:                          # catch-all for the demo
        print(f"{expected:<18} -> {type(error).__name__}: {error}")

# ---------------------------------------------------------------------------
# 4. Several except blocks
# ---------------------------------------------------------------------------
print("--- 4. multiple excepts ---")


def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
    except TypeError:
        print("Both values must be numbers")


print(divide(10, 2))
print(divide(10, 0))
print(divide(10, "x"))

# One handler for several errors
try:
    int("abc")
except (ValueError, TypeError):
    print("Bad value or bad type")

# ---------------------------------------------------------------------------
# 5. else and finally
# ---------------------------------------------------------------------------
print("--- 5. else and finally ---")
data = {"name": "web-01"}
try:
    owner = data["owner"]
except KeyError:
    print("No owner tag")             # runs only if an error happened
else:
    print("Owner found:", owner)      # runs only if NO error happened
finally:
    print("Check finished")           # ALWAYS runs (good for cleanup)

# ---------------------------------------------------------------------------
# 6. raise: create your own errors
# ---------------------------------------------------------------------------
print("--- 6. raise ---")


def check_cpu(value):
    if value < 0 or value > 100:
        raise ValueError("CPU must be between 0 and 100")
    return value


try:
    check_cpu(140)
except ValueError as error:
    print(f"Invalid input: {error}")

print(check_cpu(55))                 # valid input passes straight through

# ---------------------------------------------------------------------------
# 7. A safe conversion helper
# ---------------------------------------------------------------------------
print("--- 7. safe conversion ---")


def to_int(value, default=0):
    """Convert value to int, or return default if it is not a valid number."""
    try:
        return int(value)
    except (ValueError, TypeError):
        return default


print(to_int("42"))                  # 42
print(to_int("abc"))                 # 0
print(to_int(None, default=-1))      # -1

# ---------------------------------------------------------------------------
# 8. Handling missing files
# ---------------------------------------------------------------------------
print("--- 8. missing files ---")
try:
    with open("does_not_exist.txt") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found. Check the name and the folder.")

# ---------------------------------------------------------------------------
# 9. Retry pattern: try again after a failure
# ---------------------------------------------------------------------------
print("--- 9. retry ---")
attempts = 0
while attempts < 5:
    attempts += 1
    try:
        if attempts < 3:
            raise ConnectionError("server not ready")    # pretend it fails twice
        print(f"Connected on attempt {attempts}")
        break
    except ConnectionError as error:
        print(f"Attempt {attempts} failed: {error}")
else:
    print("All attempts failed")

# ---------------------------------------------------------------------------
# 10. Good habits
# ---------------------------------------------------------------------------
# - Catch SPECIFIC exceptions (ValueError), not a bare "except:" that hides bugs
# - Keep the try block small: only the line that might fail
# - Print or log a clear message so you know what went wrong
# - Do not use try/except to hide errors you should fix
print("Next: 13_imports_and_modules.py")
