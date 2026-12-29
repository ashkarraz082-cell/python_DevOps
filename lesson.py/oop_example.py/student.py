class Student:
    def __init__(self, name, is_female, age):
        print("into student constructor")
        self.name = name
        self.is_female = is_female
        self.age = age

    def grade_avg_calc(self, grades):
        print("into Student grade_avg_calc method")
        sum = 0
        for grade in grades:
            print(f"grade = {grade}")
            sum += grade
        avg = sum / len(grades)
        print(f"average = {avg}")
        return avg
    def is_adult(self):
        if self.age >= 18:
            print(f"{self.name} is an adult")
        else:
            print(f"{self.name} is not an adult")    
    