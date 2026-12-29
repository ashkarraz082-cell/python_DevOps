from pathlib import Path
import subprocess

class FileEdit:
    def __init__(self):
        # התיקייה שבה נמצא הסקריפט, ושם גם קובץ ה-log
        self.here = Path(__file__).resolve().parent
        # temp_dir ייווצר ליד הסקריפט
        self.new_dir = self.here / "temp_dir"

    class FileManager:

     def __init__(self):
        # התיקייה שבה נמצא הסקריפט
        self.here = Path(__file__).resolve().parent

        # התיקייה החדשה שתיווצר ליד הסקריפט
        self.new_dir = self.here / "temp_dir"

    def create_directory(self):
        self.new_dir.mkdir(exist_ok=True)
        print("new dir named temp_dir was created")

    def create_files(self):
        # Create 3 log files
        for num in range(1, 4):
            log_file = self.new_dir / f"{num}.log"
            log_file.touch()

        # Create 4 data files
        for num in range(1, 5):
            data_file = self.new_dir / f"{num}.data"
            data_file.touch()

        print("3 log files and 4 data files were created")

    def move_crash_log(self):
     crash_log = self.here / "bruteForceLogs.log"

     if crash_log.exists():
        subprocess.run(
            ["powershell", "-Command", "Move-Item", str(crash_log), str(self.new_dir)],
            check=True
        )
        print("bruteForce_crash.log was moved successfully")
     else:
         print("bruteForce_crash.log does not exist")
       
        
    def check_for_panic(self):
        for log_file in sorted(self.new_dir.glob("*.log")):
            text = log_file.read_text(encoding="utf-8", errors="ignore")
            count = text.lower().count("kernel panic")
            if count > 0:
                print(f"Kernel panic found in {log_file.name} ({count} times)")
            else:
                print(f"No kernel panic in {log_file.name}")