import sys
from importlib import metadata

# ---------------------------------------------------------------------------
# THE IDEA
# ---------------------------------------------------------------------------
# A PACKAGE is code written by someone else that you install (from PyPI).
# Different projects may need DIFFERENT versions of the same package.
# A VIRTUAL ENVIRONMENT is a private folder of packages for ONE project, so
# projects never break each other. One venv per project is the standard habit.
#
# Create it (terminal, inside your project folder):
#     python3 -m venv .venv              (Windows: python -m venv .venv)
# Activate it:
#     source .venv/bin/activate          (macOS / Linux)
#     .venv\Scripts\activate             (Windows cmd / PowerShell)
#   The prompt then starts with (.venv)
# Install packages (only inside the active venv):
#     python -m pip install requests
# Inspect:
#     python -m pip list
#     python -m pip show requests
# Save the exact packages your project needs:
#     python -m pip freeze > requirements.txt
# Recreate the environment on another computer:
#     python -m pip install -r requirements.txt
# Leave the environment:
#     deactivate
# Remove packages:
#     python -m pip uninstall requests
#
# Never commit the .venv folder to git. Commit requirements.txt instead.
# (The .gitignore in this project already ignores .venv.)

# ---------------------------------------------------------------------------
# 1. Am I inside a virtual environment?
# ---------------------------------------------------------------------------
print("--- 1. environment check ---")
in_venv = sys.prefix != sys.base_prefix      # these differ inside a venv
print("Python running   :", sys.executable)
print("Python version   :", sys.version.split()[0])
print("Inside a venv?   :", in_venv)
if not in_venv:
    print("Tip: create one with   python3 -m venv .venv   then activate it.")

# ---------------------------------------------------------------------------
# 2. Is a package installed? Which version?
# ---------------------------------------------------------------------------
print("--- 2. package check ---")


def package_version(name):
    """Return the installed version of a package, or None if it is missing."""
    try:
        return metadata.version(name)
    except metadata.PackageNotFoundError:
        return None


for package in ["requests", "pip"]:
    version = package_version(package)
    if version:
        print(f"{package} {version} is installed")
    else:
        print(f"{package} is NOT installed")

# ---------------------------------------------------------------------------
# 3. Using a package only if it is available
# ---------------------------------------------------------------------------
print("--- 3. optional package ---")
try:
    import requests                           # a very popular third-party package
except ModuleNotFoundError:
    requests = None
    print("requests is not installed.")
    print("Install it with:  python -m pip install requests")
    print("Then run this script again.")

if requests:
    print("requests version:", requests.__version__)
    # A real call would look like this (needs internet, so it is commented out):
    #   response = requests.get("https://api.github.com")
    #   print(response.status_code)           # 200 means success
    #   print(response.json())                # JSON text -> Python dict (script 15!)
    print("requests is ready to use.")

# ---------------------------------------------------------------------------
# 4. Listing everything installed
# ---------------------------------------------------------------------------
print("--- 4. installed packages ---")
installed = sorted(
    (dist.metadata["Name"], dist.version) for dist in metadata.distributions()
)
print(len(installed), "packages visible to this Python")
for name, version in installed[:10]:
    print(f"  {name} {version}")
if len(installed) > 10:
    print("  ...")
print("(Inside a fresh venv you will normally see only pip.)")

# ---------------------------------------------------------------------------
# 5. A requirements.txt looks like this
# ---------------------------------------------------------------------------
print("--- 5. requirements.txt ---")
print("""requests==2.32.3
python-dotenv==1.0.1
""")
print("Course content finished. See the README for the practice projects.")
