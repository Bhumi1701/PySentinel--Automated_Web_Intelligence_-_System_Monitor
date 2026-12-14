import os
from datetime import datetime
from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck
from config import load_config

# Enable ANSI colour codes in Windows terminals
os.system("")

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

    return checks


def run_all_checks(cfg):
    """Run every configured check, print colour-coded output, and return results."""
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
    return results


def main():
    cfg = load_config()
    run_all_checks(cfg)


if __name__ == "__main__":
    main()