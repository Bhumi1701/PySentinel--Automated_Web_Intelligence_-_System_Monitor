import os
import shutil


def human_size(num_bytes):
    """Convert raw bytes into a readable string (e.g., 5.0 MB)."""
    size_value = float(num_bytes)
    units = ["B", "KB", "MB", "GB", "TB"]

    for unit in units:
        if size_value < 1024.0 or unit == "TB":
            return f"{size_value:.1f} {unit}"
        size_value /= 1024.0


class Check:
    """Base class for all PySentinel health checks."""

    def __init__(self, name):
        self.name = name

    def run(self):
        raise NotImplementedError("Subclasses must implement the run() method.")

    def _result(self, status, detail):
        return {
            "name": self.name,
            "status": status,
            "detail": detail,
        }

        
class DiskSpaceCheck(Check):
    """Checks whether free disk space is above the configured threshold."""

    def __init__(self, path=".", min_free_percent=15.0):
        super().__init__(name=f"DiskSpace ({path})")
        self.path = path
        self.min_free_percent = min_free_percent

    def run(self):
        if not os.path.exists(self.path):
            return self._result("FAIL", f"Path '{self.path}' does not exist.")

        usage = shutil.disk_usage(self.path)
        free_percent = (usage.free / usage.total) * 100 if usage.total > 0 else 0.0
        free_gb = usage.free / (1024 ** 3)
        total_gb = usage.total / (1024 ** 3)

        detail = f"{free_gb:.2f} GB free / {total_gb:.2f} GB total ({free_percent:.1f}% free)"

        if free_percent < self.min_free_percent:
            return self._result("FAIL", detail)
        if free_percent < self.min_free_percent + 5.0:
            return self._result("WARN", detail)
        return self._result("OK", detail)


class FolderSizeCheck(Check):
    """Checks whether a folder's total size stays under max_folder_mb."""

    def __init__(self, path=".", max_folder_mb=500.0):
        super().__init__(name=f"FolderSize ({path})")
        self.path = path
        self.max_folder_mb = max_folder_mb

    def run(self):
        if not os.path.isdir(self.path):
            return self._result("FAIL", f"Folder '{self.path}' does not exist.")

        total_bytes = 0
        for current_root, _dirs, filenames in os.walk(self.path):
            for filename in filenames:
                filepath = os.path.join(current_root, filename)
                try:
                    total_bytes += os.path.getsize(filepath)
                except (PermissionError, OSError):
                    continue

        total_mb = total_bytes / (1024 ** 2)
        detail = f"{human_size(total_bytes)} used (limit: {self.max_folder_mb} MB)"

        if total_mb > self.max_folder_mb:
            return self._result("FAIL", detail)
        if total_mb > self.max_folder_mb * 0.8:
            return self._result("WARN", detail)
        return self._result("OK", detail)


class LargeFileCheck(Check):
    """Checks whether any single file in a folder exceeds max_file_mb."""

    def __init__(self, path=".", max_file_mb=100.0):
        super().__init__(name=f"LargeFile ({path})")
        self.path = path
        self.max_file_mb = max_file_mb

    def run(self):
        if not os.path.isdir(self.path):
            return self._result("FAIL", f"Folder '{self.path}' does not exist.")

        largest_bytes = 0
        largest_path = None

        for current_root, _dirs, filenames in os.walk(self.path):
            for filename in filenames:
                filepath = os.path.join(current_root, filename)
                try:
                    size = os.path.getsize(filepath)
                    if size > largest_bytes:
                        largest_bytes = size
                        largest_path = filepath
                except (PermissionError, OSError):
                    continue

        if largest_path is None:
            return self._result("OK", "No files found in folder.")

        largest_mb = largest_bytes / (1024 ** 2)
        detail = f"Largest: {os.path.basename(largest_path)} ({human_size(largest_bytes)}, limit: {self.max_file_mb} MB)"

        if largest_mb > self.max_file_mb:
            return self._result("FAIL", detail)
        if largest_mb > self.max_file_mb * 0.8:
            return self._result("WARN", detail)
        return self._result("OK", detail)