import os
from pathlib import Path
default_base = Path.home() / "workplace_demo"
# os.mkdir(default_base)
parent_dir = default_base.parent #getting one level up
current_path = Path.cwd()
print (f"current path = {current_path}")
reports_dir = parent_dir / "automation_workplace"/"reports"/"monthly"
reports_dir.mkdir(parents=True, exist_ok=True)
target_file = reports_dir / "summery.csv"
print("Path", target_file)
print("end of code")