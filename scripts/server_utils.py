"""
server_utils.py - our own small module
======================================
This file is NOT run directly in the course. Script 13 imports it:

    import server_utils
    from server_utils import percent, cpu_label

Any .py file can be imported as a module, as long as Python can find it.
"""

APP_NAME = "Server Toolkit"      # a module can hold variables too


def percent(part, total):
    """Return part as a percentage of total, rounded to 1 decimal place."""
    return round(part / total * 100, 1)


def cpu_label(cpu):
    """Return CRITICAL, WARNING or OK for a CPU percentage."""
    if cpu >= 90:
        return "CRITICAL"
    if cpu >= 70:
        return "WARNING"
    return "OK"


def busy_servers(servers, limit=75):
    """Return the names of servers at or above the CPU limit."""
    return [s["name"] for s in servers if s["cpu"] >= limit]


# This block runs ONLY when you execute this file directly
# (python3 scripts/server_utils.py). It does NOT run when the file is imported.
# It is the standard place for quick self-tests and demos.
if __name__ == "__main__":
    print("Running server_utils.py directly")
    print(percent(45, 60))
    print(cpu_label(85))
