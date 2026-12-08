"""
run_all.py - run every lesson script and report which ones pass.

Usage:
    python3 run_all.py              # summary only
    python3 run_all.py --verbose    # also show each script's output

Use it to check that everything works on your computer before a class or
before you push to GitHub. Script 05 asks questions, so this runner types
the answers for it automatically.
"""

import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SCRIPTS_DIR = BASE_DIR / "scripts"

# Answers typed automatically into the interactive script (one per input() call)
FAKE_INPUT = {
    "05_input_and_conversion.py": "Ada\n5\n72.5\n8080\n\n",
}


def main():
    verbose = "--verbose" in sys.argv
    scripts = sorted(SCRIPTS_DIR.glob("[0-9][0-9]_*.py"))
    if not scripts:
        print("No lesson scripts found in", SCRIPTS_DIR)
        return 1

    failures = 0
    print(f"Python {sys.version.split()[0]} ({sys.executable})\n")
    for script in scripts:
        result = subprocess.run(
            [sys.executable, str(script)],
            input=FAKE_INPUT.get(script.name, ""),
            capture_output=True,
            text=True,
            cwd=BASE_DIR,
        )
        passed = result.returncode == 0
        print(f"{'PASS' if passed else 'FAIL'}  {script.name}")
        if verbose and result.stdout:
            print(result.stdout)
        if not passed:
            failures += 1
            print(result.stderr)

    print()
    if failures:
        print(f"{failures} of {len(scripts)} scripts FAILED")
        return 1
    print(f"All {len(scripts)} scripts passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
