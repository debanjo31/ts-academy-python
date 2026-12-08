"""
06 - Lists
==========
Run it:   python3 scripts/06_lists.py

What you will learn
  - Creating lists and reading items by index
  - Slicing and membership (in)
  - Adding, removing and sorting: append, insert, extend, remove, pop, sort
  - Copying lists safely, list comprehensions, nested lists
"""

# A list is an ORDERED, CHANGEABLE collection written with [ ]

# ---------------------------------------------------------------------------
# 1. Creating lists and reading items
# ---------------------------------------------------------------------------
print("--- 1. create and index ---")
servers = ["web-01", "web-02", "db-01"]
ports = [22, 80, 443, 8080, 5432]
mixed = ["web-01", 8080, 72.5, True]     # a list can hold different types
empty = []                               # an empty list

print(servers)
print(servers[0])        # web-01   (indexes START AT 0)
print(servers[1])        # web-02
print(servers[-1])       # db-01    (negative index counts from the end)
print(servers[-2])       # web-02
print(len(servers))      # 3        (number of items)
print(len(empty))        # 0

# servers[3] would raise IndexError: the last valid index is len(servers) - 1

# ---------------------------------------------------------------------------
# 2. Slicing: list[start:stop]   (start included, stop EXCLUDED)
# ---------------------------------------------------------------------------
print("--- 2. slicing ---")
print(ports[1:3])        # [80, 443]
print(ports[:2])         # [22, 80]        from the start
print(ports[2:])         # [443, 8080, 5432]   to the end
print(ports[-2:])        # [8080, 5432]    last two
print(ports[::2])        # [22, 443, 5432] every second item
print(ports[::-1])       # reversed copy
print(ports)             # slicing never changes the original

# ---------------------------------------------------------------------------
# 3. Membership: in / not in
# ---------------------------------------------------------------------------
print("--- 3. membership ---")
print(80 in ports)               # True
print(3306 in ports)             # False
print("cache-01" not in servers)  # True

# ---------------------------------------------------------------------------
# 4. Changing items
# ---------------------------------------------------------------------------
print("--- 4. changing items ---")
servers[0] = "web-10"            # replace an item by index
print(servers)
servers[0] = "web-01"            # put it back

# ---------------------------------------------------------------------------
# 5. Adding items
# ---------------------------------------------------------------------------
print("--- 5. adding items ---")
servers.append("cache-01")           # add ONE item at the end
print(servers)
servers.insert(1, "lb-01")           # insert at position 1 (others shift right)
print(servers)
servers.extend(["batch-01", "batch-02"])   # add MANY items at the end
print(servers)
print(["a", "b"] + ["c"])            # + joins two lists into a new one
print(["ok"] * 3)                    # repeat a list

# append vs extend: a common surprise
numbers = [1, 2]
numbers.append([3, 4])               # adds the whole list as ONE item
print(numbers)                       # [1, 2, [3, 4]]
numbers = [1, 2]
numbers.extend([3, 4])               # adds each item
print(numbers)                       # [1, 2, 3, 4]

# ---------------------------------------------------------------------------
# 6. Removing items
# ---------------------------------------------------------------------------
print("--- 6. removing items ---")
servers.remove("lb-01")              # remove the FIRST matching value
print(servers)
last = servers.pop()                 # remove AND return the last item
print("popped:", last)
first = servers.pop(0)               # pop(index) removes that position
print("popped:", first)
print(servers)
del servers[0]                       # delete by index (returns nothing)
print(servers)
servers.clear()                      # remove everything
print(servers)

# remove() raises ValueError if the value is not in the list. Check first:
backup = ["web-01", "db-01"]
if "cache-01" in backup:
    backup.remove("cache-01")
else:
    print("cache-01 not found, nothing to remove")

# ---------------------------------------------------------------------------
# 7. Searching and counting
# ---------------------------------------------------------------------------
print("--- 7. searching ---")
letters = ["a", "b", "c", "b", "b"]
print(letters.index("c"))            # 2   position of the first match
print(letters.count("b"))            # 3   how many times it appears

# ---------------------------------------------------------------------------
# 8. Sorting and reversing
# ---------------------------------------------------------------------------
print("--- 8. sorting ---")
cpu_values = [45, 91, 12, 78, 83]
cpu_values.sort()                    # sorts IN PLACE (changes the list)
print(cpu_values)
cpu_values.sort(reverse=True)        # biggest first
print(cpu_values)

names = ["web-02", "db-01", "web-01"]
print(sorted(names))                 # sorted() returns a NEW list, original is untouched
print(names)
names.reverse()                      # reverses in place
print(names)

# ---------------------------------------------------------------------------
# 9. Useful functions on lists
# ---------------------------------------------------------------------------
print("--- 9. min, max, sum ---")
values = [45, 91, 12, 78, 83]
print(min(values), max(values), sum(values))
print("average:", sum(values) / len(values))

# ---------------------------------------------------------------------------
# 10. Copying: a = b does NOT copy
# ---------------------------------------------------------------------------
print("--- 10. copying ---")
original = ["web-01", "web-02"]
alias = original                     # both names point to the SAME list
alias.append("web-03")
print(original)                      # it changed too!

safe_copy = original.copy()          # a real, independent copy (or list(original), or original[:])
safe_copy.append("web-04")
print(original)                      # unchanged
print(safe_copy)

# ---------------------------------------------------------------------------
# 11. List comprehensions: build a new list in one line
# ---------------------------------------------------------------------------
print("--- 11. comprehensions ---")
numbers = [1, 2, 3, 4, 5]
squares = [n * n for n in numbers]
print(squares)                       # [1, 4, 9, 16, 25]
evens = [n for n in numbers if n % 2 == 0]       # with a condition
print(evens)                         # [2, 4]
upper = [s.upper() for s in ["web-01", "db-01"]]
print(upper)

# ---------------------------------------------------------------------------
# 12. Nested lists (a list inside a list)
# ---------------------------------------------------------------------------
print("--- 12. nested lists ---")
grid = [
    ["web-01", "prod"],
    ["db-01", "prod"],
    ["web-03", "dev"],
]
print(grid[0])                       # ['web-01', 'prod']
print(grid[2][1])                    # dev   (row 2, column 1)
for row in grid:
    print(row[0], "->", row[1])

# ---------------------------------------------------------------------------
# 13. Unpacking
# ---------------------------------------------------------------------------
print("--- 13. unpacking ---")
name, env = ["web-01", "prod"]
print(name, env)
first, *rest = [10, 20, 30, 40]      # * collects the leftovers
print(first, rest)
print("Next: 07_dictionaries.py")
