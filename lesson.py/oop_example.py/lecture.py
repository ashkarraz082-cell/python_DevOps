class Lecturer:
    def __init__(self, name, department):
        self.name = name
        self.department = department

    def calculate_salary(self, salary, tax):
        salary_after_tax = salary - (salary * tax)
        return salary_after_tax
