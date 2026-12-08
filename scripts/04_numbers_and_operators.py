"""
04 - Numbers and Operators
==========================
Run it:   python3 scripts/04_numbers_and_operators.py

What you will learn
  - Arithmetic operators (including // % **)
  - Shortcut operators such as +=
  - Comparison and logical operators
  - Handy number functions
"""

# ---------------------------------------------------------------------------
# 1. Arithmetic
# ---------------------------------------------------------------------------
print("--- 1. arithmetic ---")
print(10 + 4)        # 14    addition
print(10 - 4)        # 6     subtraction
print(10 * 4)        # 40    multiplication
print(10 / 4)        # 2.5   division ALWAYS gives a float
print(10 // 4)       # 2     floor division (drops the decimal part)
print(10 % 4)        # 2     remainder (modulo)
print(2 ** 3)        # 8     power
print(10 / 5)        # 2.0   still a float

# Order of operations is like maths: brackets, powers, * / // %, then + -
print(2 + 3 * 4)     # 14
print((2 + 3) * 4)   # 20

# Practical uses of // and %
total_minutes = 135
hours = total_minutes // 60
minutes = total_minutes % 60
print(f"{total_minutes} minutes = {hours}h {minutes}m")

number = 7
print("even" if number % 2 == 0 else "odd")      # % is great for even/odd checks

# ---------------------------------------------------------------------------
# 2. Updating a variable with shortcuts
# ---------------------------------------------------------------------------
print("--- 2. shortcut operators ---")
cpu = 72.5
cpu += 10            # same as cpu = cpu + 10
print(cpu)           # 82.5
cpu -= 2.5
cpu *= 2
cpu /= 4
print(cpu)           # 40.0

count = 0
count += 1           # the classic counter
count += 1
print(count)         # 2

# ---------------------------------------------------------------------------
# 3. Comparison operators give True or False
# ---------------------------------------------------------------------------
print("--- 3. comparisons ---")
print(5 == 5)        # True    equal
print(5 != 3)        # True    not equal
print(5 > 3, 5 < 3)  # True False
print(5 >= 5, 5 <= 4)    # True False
print("a" == "A")    # False   text comparison is case-sensitive
print("apple" < "banana")    # True   alphabetical order

# A single = ASSIGNS a value. A double == COMPARES. Do not mix them up.
limit = 80           # assignment
print(limit == 80)   # comparison

# You can chain comparisons
cpu = 55
print(0 <= cpu <= 100)       # True

# ---------------------------------------------------------------------------
# 4. Logical operators combine conditions
# ---------------------------------------------------------------------------
print("--- 4. and / or / not ---")
env = "prod"
cpu = 85
print(env == "prod" and cpu > 80)    # True  (both must be true)
print(env == "dev" or cpu > 80)      # True  (at least one must be true)
print(not cpu > 80)                  # False (reverses the result)

# ---------------------------------------------------------------------------
# 5. Built-in number functions
# ---------------------------------------------------------------------------
print("--- 5. number functions ---")
print(abs(-15))              # 15
print(round(2.567, 1))       # 2.6
print(round(2.5), round(3.5))   # 2 4   (Python rounds .5 to the nearest EVEN number)
print(min(4, 9, 2), max(4, 9, 2))    # 2 9
print(sum([10, 20, 30]))     # 60
print(divmod(17, 5))         # (3, 2)  quotient and remainder together
print(pow(2, 10))            # 1024

# ---------------------------------------------------------------------------
# 6. Float surprises (computers store decimals in binary)
# ---------------------------------------------------------------------------
print("--- 6. float precision ---")
print(0.1 + 0.2)                     # 0.30000000000000004
print(round(0.1 + 0.2, 2))           # 0.3   round when you display money or percentages

# ---------------------------------------------------------------------------
# 7. Practise: disk usage
# ---------------------------------------------------------------------------
print("--- 7. practise ---")
disk_total_gb = 500
disk_used_gb = 372
percent_used = disk_used_gb / disk_total_gb * 100
print(f"Disk used: {percent_used:.1f}%")
print(f"Free: {disk_total_gb - disk_used_gb} GB")
print("Next: 05_input_and_conversion.py")
