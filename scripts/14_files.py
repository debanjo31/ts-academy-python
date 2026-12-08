from pathlib import Path

# ---------------------------------------------------------------------------
# 0. Paths: always build them from THIS file's location
# ---------------------------------------------------------------------------
# If you wrote open("data/servers.json"), the script would only work when you
# start it from the project root. Building the path from __file__ works from
# anywhere, so VS Code, a terminal, or a scheduler can all run it.
BASE_DIR = Path(__file__).resolve().parent.parent    # the project folder
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)                      # create it if missing
print("Project folder:", BASE_DIR)
print("Output folder :", OUTPUT_DIR)

notes_file = OUTPUT_DIR / "notes.txt"

# ---------------------------------------------------------------------------
# 1. Writing: mode "w" creates the file (or REPLACES it if it exists)
# ---------------------------------------------------------------------------
print("--- 1. write ---")
with open(notes_file, "w") as file:      # "with" closes the file for us automatically
    file.write("Hello\n")                # \n ends the line. write() does not add one.
    file.write("Second line\n")
print("Wrote", notes_file.name)

# ---------------------------------------------------------------------------
# 2. Reading the whole file
# ---------------------------------------------------------------------------
print("--- 2. read ---")
with open(notes_file) as file:           # default mode is "r" (read)
    content = file.read()
print(content)
print(type(content), len(content))

# ---------------------------------------------------------------------------
# 3. Appending: mode "a" adds to the end without erasing
# ---------------------------------------------------------------------------
print("--- 3. append ---")
with open(notes_file, "a") as file:
    file.write("Third line (appended)\n")

# ---------------------------------------------------------------------------
# 4. Reading line by line (best for big files: only one line in memory)
# ---------------------------------------------------------------------------
print("--- 4. line by line ---")
with open(notes_file) as file:
    for number, line in enumerate(file, start=1):
        print(f"{number}: {line.strip()}")           # strip() removes the trailing \n

# ---------------------------------------------------------------------------
# 5. Reading all lines into a list
# ---------------------------------------------------------------------------
print("--- 5. readlines ---")
with open(notes_file) as file:
    lines = file.readlines()
print(lines)                                          # note the \n on each item
clean = [line.strip() for line in lines]
print(clean)

# ---------------------------------------------------------------------------
# 6. Writing many lines at once
# ---------------------------------------------------------------------------
print("--- 6. write a list of lines ---")
servers = ["web-01", "web-02", "db-01"]
report_file = OUTPUT_DIR / "servers.txt"
with open(report_file, "w") as file:
    for server in servers:
        file.write(server + "\n")
    # file.writelines([s + "\n" for s in servers]) does the same
print(report_file.read_text())                        # pathlib shortcut to read

# ---------------------------------------------------------------------------
# 7. pathlib shortcuts for small files
# ---------------------------------------------------------------------------
print("--- 7. pathlib shortcuts ---")
quick = OUTPUT_DIR / "quick.txt"
quick.write_text("Written in one line\n")             # open + write + close
print(quick.read_text().strip())

# ---------------------------------------------------------------------------
# 8. Checking if a file exists, and deleting
# ---------------------------------------------------------------------------
print("--- 8. exists and delete ---")
print(quick.exists())                                 # True
quick.unlink()                                        # delete the file
print(quick.exists())                                 # False
print((OUTPUT_DIR / "missing.txt").exists())          # False

# ---------------------------------------------------------------------------
# 9. Handling a missing file safely
# ---------------------------------------------------------------------------
print("--- 9. missing file ---")
missing = OUTPUT_DIR / "nope.txt"
try:
    with open(missing) as file:
        print(file.read())
except FileNotFoundError:
    print(f"{missing.name} does not exist yet")

# ---------------------------------------------------------------------------
# 10. Listing files in a folder
# ---------------------------------------------------------------------------
print("--- 10. listing files ---")
for path in sorted(OUTPUT_DIR.glob("*.txt")):         # *.txt matches every .txt file
    print(path.name, path.stat().st_size, "bytes")

# ---------------------------------------------------------------------------
# 11. Practise: count lines and words in a file
# ---------------------------------------------------------------------------
print("--- 11. practise ---")
with open(notes_file) as file:
    text = file.read()
print("Lines:", len(text.splitlines()))
print("Words:", len(text.split()))
print("Next: 15_json.py")
