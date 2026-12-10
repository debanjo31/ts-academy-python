import json
import csv

def load_servers(filename):
    try:
        with open(filename) as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Error: {filename} not found")
        return None

def count_status(servers):
    running = 0
    stopped = 0
    for server in servers:
        if server["status"] == "running":
            running += 1
        elif server["status"] == "stopped":
            stopped += 1
    return running, stopped

def find_missing_owner(servers):
    missing = []
    for server in servers:
        if "owner" not in server["tags"]:
            missing.append(server["name"])
    return missing

def find_high_cpu(servers):
    high = []
    for server in servers:
        if server["cpu"] >= 80:
            high.append(server)
    return high

def save_report(flagged, filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "env", "status", "cpu"])
        for server in flagged:
            writer.writerow([server["name"], server["env"], server["status"], server["cpu"]])

servers = load_servers("servers.json")

if servers is not None:
    print(f"Servers: {len(servers)}")
    running, stopped = count_status(servers)
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")
    missing = find_missing_owner(servers)
    print(f"Missing owner tag: {', '.join(missing)}")
    high_cpu = find_high_cpu(servers)
    print(f"High CPU (80%+): {', '.join(s['name'] for s in high_cpu)}")
    save_report(high_cpu, "report.csv")
    print("Report saved to report.csv")