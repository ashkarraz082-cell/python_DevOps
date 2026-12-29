import shutil


class DiskUsage:
    def __init__(self, path="."):
        self.path = path

    def get_usage(self):
        usage = shutil.disk_usage(self.path)

        gb = 1024**3  # GiB
        used_percent = usage.used / usage.total * 100

        print(f"Total: {usage.total / gb:.2f} GiB")
        print(f"Used:  {usage.used / gb:.2f} GiB ({used_percent:.1f}%)")
        print(f"Free:  {usage.free / gb:.2f} GiB")

        return used_percent

    def is_above_threshold(self, threshold):
        self.threshold = threshold
        used_percent = self.get_usage()
        if used_percent > threshold:
            print(f"Disk usage is above {threshold}%")
        else:
            print(f"Disk usage is below {threshold}%")
        return used_percent > threshold