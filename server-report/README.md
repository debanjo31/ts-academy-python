# Server Report

## Author: Adesanya Habib Olaniyi

A Python script that reads a server inventory from servers.json and prints a short health and tagging report.

## What it does
- Loads servers.json and handles a missing file with a clear error message
- Counts running and stopped servers
- Lists servers with no owner tag
- Flags servers using 80% CPU or more
- Saves the flagged servers to report.csv

## How to run
1. Make sure Python 3.10 or newer is installed
2. Put servers.json in the same folder as inventory.py
3. Run: python inventory.py

## Expected output
Servers: 7
Running: 5
Stopped: 2
Missing owner tag: web-03, cache-01
High CPU (80%+): web-01, cache-01
Report saved to report.csv