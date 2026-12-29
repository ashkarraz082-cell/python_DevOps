from disk_usage import DiskUsage
from file_edit import FileEdit

threshold = 60

disk = DiskUsage(".")

print("Disk usage at start:")
disk.get_usage()

editor = FileEdit()

editor.create_directory()
editor.create_files()       # יצירת 3 קובצי log ו-4 קובצי data
editor.move_crash_log()     # העברת bruteForce_crash.log

print("\nScanning log files:")
editor.check_for_panic()

print("\nChecking disk usage threshold:")
disk.is_above_threshold(threshold)



