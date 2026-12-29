import statistics
from pathlib import Path
import yaml

current_file = Path(__file__)
file = current_file.parent/"yaml_example.yaml"
with open (file,"r",encoding="utf-8") as f:
    content = yaml.safe_load(f)
student = content["Student"]
grades = content["Grades"]
average_grade = statistics.mean(grades)
is_female = content["IsFemale"]
print(f"student:{student}")
print(f"grades:{grades}")
print(f"average grade:{average_grade}")
print(f"is female:{is_female} ")
print("cod end")