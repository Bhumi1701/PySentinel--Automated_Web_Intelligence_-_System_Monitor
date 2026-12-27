import json
import os
import sys
from datetime import datetime
from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck, WebsiteCheck
from config import load_config

# Enable ANSI colour codes in Windows terminals
os.system("")

HISTORY_FILE = "history.json"
MAX_HISTORY_RUNS = 50

COLORS = {
    "OK": "\033[92m",      # Green
    "WARN": "\033[93m",    # Yellow
    "FAIL": "\033[91m",    # Red
    "RESET": "\033[0m",
}


def build_checks(cfg):
    """Create check objects from the loaded JSON config."""
    checks = [
        DiskSpaceCheck(
            path=cfg.get("disk_path", "."),
            min_free_percent=cfg.get("min_free_percent", 15.0),
        )
    ]

    for folder in cfg.get("folders_to_watch", ["."]):
        checks.append(
            FolderSizeCheck(
                path=folder,
                max_folder_mb=cfg.get("max_folder_mb", 500.0),
            )
        )
        checks.append(
            LargeFileCheck(
                path=folder,
                max_file_mb=cfg.get("max_file_mb", 100.0),
            )
        )
        

    for url in cfg.get("websites", []):
        checks.append(
            WebsiteCheck(
                url=url,
                timeout=cfg.get("website_timeout_sec", 5.0),
                warn_ms=cfg.get("website_warn_ms", 1500.0),
            )
        )
    

    return checks


def load_history():
    """Load saved run history from history.json."""
    if not os.path.exists(HISTORY_FILE):
        return []
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_history(timestamp, results):
    """Append the current run to history.json and keep only the last 50 runs."""
    history = load_history()
    history.append({
        "timestamp": timestamp,
        "results": results,
    })
    history = history[-MAX_HISTORY_RUNS:]

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=2)


def print_summary():
    """Read history.json and print how many times each check failed."""
    history = load_history()
    if not history:
        print("\nNo history found yet. Run 'python main.py' first.")
        return

    fail_counts = {}
    for run in history:
        for item in run.get("results", []):
            name = item["name"]
            if name not in fail_counts:
                fail_counts[name] = 0
            if item["status"] == "FAIL":
                fail_counts[name] += 1

    print(f"\nPySentinel Failure Summary (last {len(history)} run(s))")
    print("-" * 50)
    for name, count in fail_counts.items():
        print(f"  {name:<25} : {count} failure(s)")
    print("-" * 50)


def run_all_checks(cfg):
    """Run every configured check, print colour-coded output, and save to history."""
    checks = build_checks(cfg)
    results = []

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\nPySentinel Health Check - {timestamp}")
    print("-" * 60)

    for check in checks:
        result = check.run()
        results.append(result)

        status = result["status"]
        color = COLORS.get(status, "")
        reset = COLORS["RESET"]
        print(f"{color}[{status:^4}]{reset} {result['name']:<25} | {result['detail']}")

    print("-" * 60)
    save_history(timestamp, results)
    print(f"Results saved to {HISTORY_FILE} (max {MAX_HISTORY_RUNS} runs).")
    return results


def main():
    if "--summary" in sys.argv:
        print_summary()
        return

    cfg = load_config()
    run_all_checks(cfg)


if __name__ == "__main__":
    main()