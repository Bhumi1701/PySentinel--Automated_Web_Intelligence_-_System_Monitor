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