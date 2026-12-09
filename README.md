# PySentinel: Automated Web Intelligence & System Monitor

A lightweight Python system health monitor built using only the Python standard library (`os`, `shutil`, `datetime`).

## Week 1 Features
- Reports total, used, and free disk space in GB
- Calculates total folder size recursively using `os.walk`
- Lists the top 5 largest files in human-readable units (KB, MB, GB)
- Handles missing folders and `PermissionError` gracefully without crashing
- Appends a timestamped one-line summary to `health_log.txt` on every run

## How to Run
1. Make sure you have Python 3 installed.
2. Run the script from the terminal:
   python monitor.py


## Output of week 1 task:
Enter folder path to scan (press Enter for current folder): 

============================================================
PySentinel System Health Report - 2026-12-10 00:59:20
============================================================
Scanned Folder : C:\Internship\PySentinel
Disk Usage     : Total 952.48 GB | Used 286.79 GB | Free 665.69 GB (69.9% free)
Folder Size    : 38.0 KB
------------------------------------------------------------
Top 5 Largest Files:
  1.     4.8 KB  -  C:\Internship\PySentinel\.git\hooks\pre-rebase.sample
  2.     4.6 KB  -  C:\Internship\PySentinel\.git\hooks\fsmonitor-watchman.sample
  3.     3.9 KB  -  C:\Internship\PySentinel\monitor.py
  4.     3.6 KB  -  C:\Internship\PySentinel\.git\hooks\update.sample
  5.     2.7 KB  -  C:\Internship\PySentinel\.git\hooks\push-to-checkout.sample
============================================================
Snapshot saved to health_log.txt