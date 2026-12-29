from student import Student
grades_1 = [45,67,77,88,90,100]
grades_2 = [55,65,75,85,95,100]
age_1 = 30
student_1 = Student("John Doe",False,age_1)
student_2 = Student("Jane Due",True,45)
student_1.grade_avg_calc(grades_1)
student_2.grade_avg_calc(grades_2)
student_1.is_adult()
student_2.is_adult()
from lecture import Lecturer
lecturer_1 = Lecturer("Dr. Smith", "Computer Science")
salary_1 = 1000
tax_1 = 0.3
calculated_salary_1 = lecturer_1.calculate_salary(salary_1, tax_1)
print(f"Calculated Salary for {lecturer_1.name}: {calculated_salary_1}")
