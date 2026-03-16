# SSH Log Analyzer & AWS Honeypot PoC

## Overview
This repository contains a Python-based CLI tool designed to parse, analyze, and extract actionable intelligence from Linux system logs (`auth.log`).

The script processes large log files, identifies IPv4 addresses involved in failed SSH authentication attempts, aggregates the data, and generates clean reports.

## Features
* **Memory Efficient:** Processes log files line-by-line, ensuring minimal RAM consumption.
* **Regex Parsing:** Utilizes optimized regular expressions to accurately extract IP addresses from unstructured text.
* **Time-Boxing:** Allows filtering logs by a specific date.
* **CLI Interface:** Fully controllable via command-line arguments using Python's `argparse`.
* **Smart CSV Export:** Generates CSV reports for further analysis or visualization.
* **Zero Dependencies:** Built entirely using Python's Standard Library. No external packages are required.

## Context: AWS Honeypot Deployment
To test this script I deployed a deliberately vulnerable Ubuntu Server instance on AWS with port 22 exposed to the internet. Within hours, automated botnets discovered the server and initiated dictionary attacks. This script was used to parse the resulting `/var/log/auth.log` file, successfully identifying and cataloging the attacking nodes.

## Usage

### Basic Analysis
Analyze the log file and display the top 5 attacking IP addresses:
```bash
python ssh_analyzer.py --file sample_auth.log
```

### Filtering & Reporting
Filter attacks that occurred on a specific date, display the top 10 results, and export them to a CSV file:
```bash
python ssh_analyzer.py --file sample_auth.log --date 2026-03-14 -n 10 --export weekend_report
```

### Command Line Arguments
* `--file` (Required): Path to the log file.
* `-n` (Optional): Number of top IPs to display.
* `--date` (Optional): Filter logs by date (Format: `YYYY-MM-DD` or any starting string).
* `--export` (Optional): Filename for the output CSV report.
