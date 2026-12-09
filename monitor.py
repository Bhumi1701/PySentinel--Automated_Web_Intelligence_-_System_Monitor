import os
import shutil
from datetime import datetime


def human_size(num_bytes):
    """Convert raw bytes into a readable string (e.g., 5.0 MB)."""
    size_value = float(num_bytes)
    units = ["B", "KB", "MB", "GB", "TB"]

    for unit in units:
        if size_value < 1024.0 or unit == "TB":
            return f"{size_value:.1f} {unit}"
        size_value /= 1024.0


def disk_usage(path):
    """Return total, used, and free disk space in GB for the given path."""
    usage = shutil.disk_usage(path)
    bytes_per_gb = 1024 ** 3

    total_gb = usage.total / bytes_per_gb
    used_gb = usage.used / bytes_per_gb
    free_gb = usage.free / bytes_per_gb

    return total_gb, used_gb, free_gb


def folder_size(path):
    """Calculate total size in bytes of all files inside a folder."""
    total_bytes = 0

    for current_root, _dirs, filenames in os.walk(path):
        for filename in filenames:
            filepath = os.path.join(current_root, filename)
            try:
                total_bytes += os.path.getsize(filepath)
            except (PermissionError, OSError):
                # Skip protected system files or broken links
                continue

    return total_bytes


def largest_files(path, n=5):
    """Return the n largest files as a list of (size, filepath) tuples, largest first."""
    file_entries = []

    for current_root, _dirs, filenames in os.walk(path):
        for filename in filenames:
            filepath = os.path.join(current_root, filename)
            try:
                file_size = os.path.getsize(filepath)
                file_entries.append((file_size, filepath))
            except (PermissionError, OSError):
                continue

    file_entries.sort(key=lambda item: item[0], reverse=True)
    return file_entries[:n]


def log_health_snapshot(timestamp_str, free_percent, scanned_folder, total_folder_bytes):
    """Append a single-line summary of the run to health_log.txt."""
    log_line = (
        f"{timestamp_str} | Free Disk: {free_percent:.1f}% | "
        f"Folder: {scanned_folder} | Folder Size: {human_size(total_folder_bytes)}\n"
    )
    with open("health_log.txt", "a", encoding="utf-8") as log_file:
        log_file.write(log_line)


def main():
    user_input = input("Enter folder path to scan (press Enter for current folder): ").strip()
    target_folder = user_input if user_input else "."

    if not os.path.exists(target_folder) or not os.path.isdir(target_folder):
        print(f"\nError: The folder '{target_folder}' does not exist. Please check the path and try again.")
        return

    abs_target_folder = os.path.abspath(target_folder)
    timestamp_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    total_gb, used_gb, free_gb = disk_usage(abs_target_folder)
    free_percent = (free_gb / total_gb) * 100 if total_gb > 0 else 0.0
    total_folder_bytes = folder_size(abs_target_folder)
    top_files = largest_files(abs_target_folder, 5)

    print("\n" + "=" * 60)
    print(f"PySentinel System Health Report - {timestamp_str}")
    print("=" * 60)
    print(f"Scanned Folder : {abs_target_folder}")
    print(
        f"Disk Usage     : Total {total_gb:.2f} GB | "
        f"Used {used_gb:.2f} GB | Free {free_gb:.2f} GB ({free_percent:.1f}% free)"
    )
    print(f"Folder Size    : {human_size(total_folder_bytes)}")
    print("-" * 60)
    print("Top 5 Largest Files:")

    if not top_files:
        print("  No accessible files found in this folder.")
    else:
        for rank, (file_size, filepath) in enumerate(top_files, start=1):
            print(f"  {rank}. {human_size(file_size):>10}  -  {filepath}")

    print("=" * 60)

    log_health_snapshot(timestamp_str, free_percent, abs_target_folder, total_folder_bytes)
    print("Snapshot saved to health_log.txt\n")


if __name__ == "__main__":
    main()
    