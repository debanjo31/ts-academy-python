# Python Fundamentals & Automation

Hands-on lesson scripts for cloud engineering students. Every script is heavily
commented, runs on its own, and builds on the one before it. Start at `01` and
work through to `17`.

You will learn: variables, strings, numbers, lists, dictionaries, conditionals,
loops, functions, exceptions, imports and modules, files, JSON, CSV, virtual
environments and packages.

## What is inside

```
python-fundamentals-automation/
├── README.md
├── run_all.py                  # runs every script and reports PASS or FAIL
├── requirements.txt            # empty on purpose (standard library only)
├── .gitignore
├── data/
│   ├── servers.json            # sample server inventory (7 servers)
│   └── billing.csv             # sample cloud billing export (10 rows)
├── docs/
│   └── Python_Cheatsheet.pdf   # 2-page quick reference
└── scripts/
    ├── 01_hello_python.py
    ├── 02_variables_and_data_types.py
    ├── 03_strings.py
    ├── 04_numbers_and_operators.py
    ├── 05_input_and_conversion.py     # interactive: asks you questions
    ├── 06_lists.py
    ├── 07_dictionaries.py
    ├── 08_lists_of_dictionaries.py
    ├── 09_conditionals.py
    ├── 10_loops.py
    ├── 11_functions.py
    ├── 12_exceptions.py
    ├── 13_imports_and_modules.py
    ├── 14_files.py
    ├── 15_json.py
    ├── 16_csv.py
    ├── 17_virtual_envs_and_packages.py
    └── server_utils.py                # a small module imported by script 13
```

Scripts that write files (14, 15, 16) save them to an `output/` folder that is
created automatically and ignored by git.

## Topics and scripts

| Topic | Script | You will practise |
| --- | --- | --- |
| Introduction, running Python | `01` | `print`, comments, indentation, escape characters |
| Variables and data types | `02` | `str`, `int`, `float`, `bool`, `None`, `type()`, conversion, truthiness |
| Strings | `03` | f-strings, string methods, slicing, `split`, `join` |
| Numbers and operators | `04` | `+ - * / // % **`, `+=`, comparisons, `and`/`or`/`not` |
| Input and conversion | `05` | `input()`, `int()`, `float()`, cleaning user input |
| Lists | `06` | indexing, slicing, `append`, `insert`, `extend`, `remove`, `pop`, `sort`, `len`, copies, comprehensions |
| Dictionaries | `07` | `get`, `update`, `pop`, `keys`, `values`, `items`, nesting, counting |
| Lists of dictionaries | `08` | looping, filtering, finding, sorting and grouping records |
| Conditionals | `09` | `if`, `elif`, `else`, `in`, `is None`, nested conditions |
| Loops | `10` | `for`, `range`, `enumerate`, `zip`, `while`, `break`, `continue` |
| Functions | `11` | parameters, defaults, `return`, scope, docstrings, `*args`, `lambda` |
| Exceptions | `12` | `try`, `except`, `else`, `finally`, `raise`, retry loops |
| Imports and modules | `13` | `import`, `from`, standard library, your own module, `__name__` |
| Files | `14` | `open`, `with`, read, write, append, `pathlib` |
| JSON | `15` | `load`, `dump`, `loads`, `dumps`, nested data, summaries |
| CSV | `16` | `DictReader`, `DictWriter`, totals, grouping, converting types |
| Virtual environments and packages | `17` | `venv`, `pip`, `requirements.txt`, optional packages |

## Requirements

- Python 3.9 or newer (3.10+ recommended). Check with `python3 --version`
  (on Windows try `python --version`).
- VS Code with the **Python** extension (recommended), or any terminal.

## How to run a script

**In VS Code**

1. Open the project folder: File > Open Folder.
2. Open a script from the `scripts` folder.
3. Press the **Run** button (triangle, top right).

**In a terminal** (from the project folder)

```bash
# macOS / Linux
python3 scripts/01_hello_python.py

# Windows (PowerShell or cmd)
python scripts\01_hello_python.py
```

Check everything works at once:

```bash
python3 run_all.py              # PASS or FAIL for each script
python3 run_all.py --verbose    # also shows each script's output
```

## Recommended setup: a virtual environment

The scripts need no extra packages, but get into the habit of one virtual
environment per project. Script 17 explains it in detail.

```bash
# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate

# Windows PowerShell
python -m venv .venv
.venv\Scripts\Activate.ps1

# Windows cmd
.venv\Scripts\activate.bat
```

Your prompt now starts with `(.venv)`. Leave it with `deactivate`.

In VS Code, press `Ctrl+Shift+P` (Mac: `Cmd+Shift+P`), choose
**Python: Select Interpreter**, and pick the one inside `.venv`.

## How to study each script

1. Read the comments at the top of the script.
2. Run it and compare the output with the code.
3. Change a value and run it again. Predict the output before you run.
4. Uncomment the lines marked as errors to see the error messages, then comment
   them out again.
5. Write your own variation (a new list, a new function) at the bottom.

## Practice projects

Use the files in `data/` and only what you have learned. Put your solutions in a
new `projects/` folder.

**Beginner: Server Report.** Read `data/servers.json` and print:

```
Servers: 7
Running: 5
Stopped: 2
Missing owner tag: web-03, cache-01
High CPU (80%+): web-01, cache-01
```

Save the same numbers to `output/server_report.json`.

**Advanced: Team Cost and Capacity Report.** Read both data files. For each team
that appears in `billing.csv`, show total cost, total budget, whether it is over
budget, and which servers it owns (match the `owner` tag in `servers.json` to
the `team` column). Write the report to `output/team_report.csv`. Requirements:

- Split the work into functions.
- Handle missing files and missing tags without crashing.
- Print a clear summary and a list of any servers with no owner.

## Push to GitHub

1. Create an **empty** repository on GitHub (no README, no .gitignore).
2. In the project folder:

```bash
git init
git add .
git commit -m "Add Python fundamentals lesson scripts"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/python-fundamentals-automation.git
git push -u origin main
```

With the GitHub CLI you can do it in one step instead:

```bash
git init && git add . && git commit -m "Add Python fundamentals lesson scripts"
gh repo create python-fundamentals-automation --public --source=. --push
```

Check `git status` first: the `.venv/` and `output/` folders must not appear.

## Troubleshooting

| Problem | Fix |
| --- | --- |
| `python3: command not found` (Windows) | Use `python` instead of `python3` |
| `'python' is not recognized` (Windows) | Reinstall Python and tick "Add Python to PATH" |
| `IndentationError` | Use 4 spaces for each level and never mix tabs and spaces |
| `ModuleNotFoundError: No module named 'server_utils'` | Run the script from the `scripts` folder or from the project root, not by copying it elsewhere |
| `FileNotFoundError` for a data file | Make sure the `data/` folder is next to `scripts/` |
| `ModuleNotFoundError: requests` | Activate your `.venv` and run `python -m pip install requests` |
| Script 05 seems stuck | It is waiting for you to type an answer and press Enter |
| PowerShell blocks `Activate.ps1` | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then try again |

## Cheatsheet

A printable two-page summary is in `docs/Python_Cheatsheet.pdf`.
