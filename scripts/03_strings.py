"""
03 - Strings and f-strings
==========================
Run it:   python3 scripts/03_strings.py

What you will learn
  - f-strings (the best way to build text)
  - Useful string methods
  - Indexing and slicing text
  - split() and join()
"""

name = "web-01"
env = "prod"
cpu = 72.456

# ---------------------------------------------------------------------------
# 1. f-strings: put a variable or expression inside { }
# ---------------------------------------------------------------------------
print("--- 1. f-strings ---")
print(f"Server {name} runs in {env}")
print(f"CPU is {cpu}%")
print(f"Double the CPU: {cpu * 2}")                # any expression works
print(f"Upper case name: {name.upper()}")          # even method calls

# Formatting inside the braces
print(f"CPU rounded: {cpu:.1f}%")                  # 1 decimal place -> 72.5
print(f"Big number: {1234567:,}")                  # thousands separator
print(f"Padded: [{name:>10}] [{name:<10}] [{name:^10}]")   # right, left, centre
print(f"Percent: {0.256:.1%}")                     # 25.6%

# Older ways you may still see in other people's code
print("Server %s runs in %s" % (name, env))
print("Server {} runs in {}".format(name, env))
print("Server " + name + " runs in " + env)        # works, but harder to read

# ---------------------------------------------------------------------------
# 2. Common string methods (they return a NEW string, the original is unchanged)
# ---------------------------------------------------------------------------
print("--- 2. methods ---")
text = "  Web-01 Production  "
print(text.strip())                  # remove spaces at both ends
print(text.lstrip(), "|", text.rstrip())   # only left / only right
print(name.upper())                  # WEB-01
print("WEB-01".lower())              # web-01
print("web server".title())          # Web Server
print("web-01".capitalize())         # Web-01
print(name.replace("web", "api"))    # api-01
print(name.startswith("web"))        # True
print(name.endswith("01"))           # True
print(name.find("-"))                # 3   (index of first match, -1 if missing)
print(name.count("0"))               # 1
print("web-01".isalpha(), "2026".isdigit())   # False True
print(len(name))                     # 6   (number of characters)

# ---------------------------------------------------------------------------
# 3. Indexing and slicing work on strings just like on lists
# ---------------------------------------------------------------------------
print("--- 3. indexing and slicing ---")
word = "monitoring"
print(word[0])                       # m   (first character)
print(word[-1])                      # g   (last character)
print(word[0:7])                     # monitor   (start included, end excluded)
print(word[:3])                      # mon
print(word[3:])                      # itoring
print(word[::-1])                    # gnirotinom   (reversed)

# Strings are IMMUTABLE: you cannot change a character in place
# word[0] = "M"                      # TypeError
word = "M" + word[1:]                # build a new string instead
print(word)

# ---------------------------------------------------------------------------
# 4. split() turns text into a list, join() turns a list into text
# ---------------------------------------------------------------------------
print("--- 4. split and join ---")
line = "web-01,prod,running,91"
parts = line.split(",")
print(parts)                         # ['web-01', 'prod', 'running', '91']
print(parts[0], parts[3])

words = "restart the web server".split()   # no argument = split on spaces
print(words)

servers = ["web-01", "web-02", "db-01"]
print(", ".join(servers))            # web-01, web-02, db-01
print("-".join(["2026", "12", "08"]))     # 2026-12-08

# ---------------------------------------------------------------------------
# 5. Checking text with in
# ---------------------------------------------------------------------------
print("--- 5. checking text ---")
log_line = "ERROR database connection failed"
print("ERROR" in log_line)           # True
print("WARN" in log_line)            # False
print("error" in log_line.lower())   # True (ignore case)

# ---------------------------------------------------------------------------
# 6. Multi-line strings and raw strings
# ---------------------------------------------------------------------------
print("--- 6. multi-line and raw ---")
report = f"""Server report
  name : {name}
  env  : {env}
  cpu  : {cpu:.1f}%"""
print(report)

windows_path = r"C:\new\temp"        # r"..." keeps backslashes as they are
print(windows_path)

print("Next: 04_numbers_and_operators.py")
