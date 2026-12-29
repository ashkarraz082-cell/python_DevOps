from pathlib import Path
import shutil


src_file = Path.cwd()/"notes_1.txt"
dst_file = Path.cwd()/"target"/ "notes_2.txt" 

if src_file.exists():
     dst_file.parent.mkdir(parents=True, exist_ok=True)
     shutil.copy2(src_file, dst_file)

disk_ussage =shutil.disk_usage(".")



usage = shutil.disk_usage(".")

gb = 1024**3  # GiB 

print(f"Total: {usage.total / gb:.2f} GiB")
print(f"Used:  {usage.used / gb:.2f} GiB")
print(f"Free:  {usage.free / gb:.2f} GiB")
print(f"Total: {usage.total / gb:.3f} GiB")
print(f"Used:  {usage.used / gb:.3f} GiB")
print(f"Free:  {usage.free / gb:.3f} GiB")
