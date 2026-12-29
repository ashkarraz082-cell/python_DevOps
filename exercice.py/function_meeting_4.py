
def calculate_average(grades):
    calculate_total = 0
    for grade in grades:
        calculate_total += grade
        if grade > 90:
            print("exellent")
        else:
            print("not excellent")
        adding_factor = 10
        grade += adding_factor
        print (f"the new total grade is {grade}")
grades = [90,80,70,65,95,100]
calculate_average(grades)

   
         