# A line starting with # is a COMMENT. Python ignores it.
# Comments explain WHY the code does something. Use them often.

print("Hello, cloud engineer!")          # print() shows text on the screen

# ---------------------------------------------------------------------------
# 1. print() basics
# ---------------------------------------------------------------------------
print("--- 1. print basics ---")
print("Python is readable")
print("You can print", "several", "things", "at once")   # a space joins them
print("Numbers work too:", 42, 3.14, True)

# sep= changes what goes between items, end= changes what goes at the end
print("web-01", "web-02", "db-01", sep=" | ")
print("Loading", end="...")
print("done")

# ---------------------------------------------------------------------------
# 2. Quotes: single or double, just be consistent
# ---------------------------------------------------------------------------
print("--- 2. quotes ---")
print('Single quotes work')
print("Double quotes work")
print("It's easy to include an apostrophe with double quotes")
print('He said "hello" using single quotes outside')

# Triple quotes let a string span several lines
print("""This is a
multi-line
string""")

# ---------------------------------------------------------------------------
# 3. Escape characters (a backslash gives a character a special meaning)
# ---------------------------------------------------------------------------
print("--- 3. escape characters ---")
print("Line one\nLine two")        # \n = new line
print("Column1\tColumn2")          # \t = tab
print("A backslash: \\")           # \\ = one backslash
print("A quote: \"hi\"")           # \" = a double quote

# ---------------------------------------------------------------------------
# 4. Indentation: the most important Python rule
# ---------------------------------------------------------------------------
# Other languages use { } to group code. Python uses INDENTATION (4 spaces).
print("--- 4. indentation ---")
temperature = 30
if temperature > 25:
    print("It is hot")                 # indented = inside the if
    print("Drink some water")          # still inside the if
print("This line always runs")         # not indented = outside the if

# Mixing up indentation causes an IndentationError. Try uncommenting these
# two lines to see the error message (then comment them out again):
#   if temperature > 25:
#   print("This will fail")

# ---------------------------------------------------------------------------
# 5. Three ways to run Python (you will use all of them)
# ---------------------------------------------------------------------------
# a) Interactive shell : type python3 in a terminal, then one line at a time
# b) Script file       : save code in a .py file and run python3 file.py
# c) Notebook          : run code in cells (Google Colab, Jupyter)
print("--- 5. done ---")
print("You just ran a script file. Next: 02_variables_and_data_types.py")
