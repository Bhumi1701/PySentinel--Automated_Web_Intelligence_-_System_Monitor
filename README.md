# PySentinel: Automated Web Intelligence & System Monitor

A lightweight Python system health monitor built using only the Python standard library (`os`, `shutil`, `datetime`, `json`, `sys`).

---

## Week 1: System Health Snapshot

### Features
- Reports total, used, and free disk space in GB
- Calculates total folder size recursively using `os.walk`
- Lists the top 5 largest files in human-readable units (KB, MB, GB)
- Handles missing folders and `PermissionError` gracefully without crashing
- Appends a timestamped one-line summary to `health_log.txt` on every run

### How to Run
1. Make sure you have Python 3 installed.
2. Run the script from the terminal:
```bash
python monitor.py
```

### Sample Output (Week 1)
```text
Enter folder path to scan (press Enter for current folder):

============================================================
PySentinel System Health Report - 2026-12-10 00:59:20
============================================================
Scanned Folder : C:\Internship\PySentinel
Disk Usage     : Total 952.48 GB | Used 286.79 GB | Free 665.69 GB (69.9% free)
Folder Size    : 38.0 KB

Top 5 Largest Files:
  1.   4.8 KB  -  C:\Internship\PySentinel\.git\hooks\pre-rebase.sample
  2.   4.6 KB  -  C:\Internship\PySentinel\.git\hooks\fsmonitor-watchman.sample
  3.   3.9 KB  -  C:\Internship\PySentinel\monitor.py
  4.   3.6 KB  -  C:\Internship\PySentinel\.git\hooks\update.sample
  5.   2.7 KB  -  C:\Internship\PySentinel\.git\hooks\push-to-checkout.sample
============================================================
Snapshot saved to health_log.txt
```

---

## Week 2: Configurable Checks with Classes

Refactored the monitor into an object-oriented, config-driven tool with persistent run history.

### Features
- **Modular OOP Architecture (`checks.py`):** Base `Check` class with `DiskSpaceCheck`, `FolderSizeCheck`, and `LargeFileCheck` subclasses returning standardized `OK`, `WARN`, or `FAIL` dictionaries.
- **External Config (`config.json` & `config.py`):** Change thresholds (`min_free_percent`, `max_folder_mb`, `max_file_mb`) and watched folders without editing Python code.
- **Colour-Coded CLI (`main.py`):** ANSI colour-coded terminal output for quick status scanning.
- **Run History & Summary (`history.json`):** Automatically stores the last 50 runs and supports a `--summary` flag to view failure counts per check.

### How to Run (Week 2)
Run all configured checks:
```bash
python main.py
```

View failure counts across saved runs:
```bash
python main.py --summary
```

### Sample Output (Week 2)
```text
PySentinel Health Check - 2026-12-14 22:42:45
------------------------------------------------------------
[ OK ] DiskSpace (.)             | 676.61 GB free / 952.39 GB total (71.0% free)
[ OK ] FolderSize (.)            | 116.6 KB used (limit: 500.0 MB)
[ OK ] LargeFile (.)             | Largest: index.bin (40.3 KB, limit: 100.0 MB)
------------------------------------------------------------
Results saved to history.json (max 50 runs).
```

**Summary Mode (`python main.py --summary`):**
```text
PySentinel Failure Summary (last 3 run(s))
--------------------------------------------------
  DiskSpace (.)             : 1 failure(s)
  FolderSize (.)            : 0 failure(s)
  LargeFile (.)             : 0 failure(s)
--------------------------------------------------
```

---

## Internship

This project was built during the remote [Python internship](https://www.skill-me-intern.in/internships/python?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe Python internship](https://img.shields.io/static/v1?label=SkillMe&message=Python%20internship&color=4f46e5)]([https://www.skill-me-intern.in/portfolio.html?student_id=1408](https://www.skill-me-intern.in/portfolio.html?student_id=1408))

Verified Proof of Work: [https://www.skill-me-intern.in/portfolio.html?student_id=1408](https://www.skill-me-intern.in/portfolio.html?student_id=1408)