"""
05 - Input and Conversion
=========================
Run it:   python3 scripts/05_input_and_conversion.py
(This one is INTERACTIVE: it waits for you to type answers.)

What you will learn
  - input() reads what the user types
  - input() ALWAYS returns text, so numbers must be converted
  - Handling bad input safely (a first look at try/except)
"""

# ---------------------------------------------------------------------------
# 1. input() returns text
# ---------------------------------------------------------------------------
print("--- 1. input returns text ---")
name = input("What is your name? ")
print(f"Hello, {name}!")

# ---------------------------------------------------------------------------
# 2. Convert before doing maths
# ---------------------------------------------------------------------------
print("--- 2. conversion ---")
count_text = input("How many servers do you manage? ")
print(type(count_text))                  # <class 'str'>  (still text!)

count = int(count_text)                  # now it is a number
print(type(count))                       # <class 'int'>
print(f"With 2 more servers you will have {count + 2}")

# Shorter: convert straight away
cpu = float(input("Current CPU usage in percent? "))
print(f"Headroom: {100 - cpu:.1f}%")

# ---------------------------------------------------------------------------
# 3. The classic mistake: maths on text
# ---------------------------------------------------------------------------
print("--- 3. common mistake ---")
a = "5"
b = "10"
print(a + b)                 # '510'  (text is joined, not added)
print(int(a) + int(b))       # 15     (numbers are added)

# ---------------------------------------------------------------------------
# 4. What if the user types something that is not a number?
# ---------------------------------------------------------------------------
print("--- 4. safe conversion ---")
# int("abc") raises a ValueError. try/except lets us handle it. (Script 12
# covers this properly. For now, just read it.)
raw = input("Enter a port number: ")
try:
    port = int(raw)
    print(f"Port {port} accepted")
except ValueError:
    print(f"'{raw}' is not a valid number")

# ---------------------------------------------------------------------------
# 5. Default values and cleaning input
# ---------------------------------------------------------------------------
print("--- 5. defaults and cleaning ---")
env = input("Environment (press Enter for prod): ").strip().lower()
if env == "":
    env = "prod"
print(f"Using environment: {env}")

# ---------------------------------------------------------------------------
# 6. A tiny summary using everything above
# ---------------------------------------------------------------------------
print("--- 6. summary ---")
print(f"{name} manages {count} servers in {env} at {cpu}% CPU")
print("Next: 06_lists.py")
