grade_1 = 80
grade_2 = 99
grade_3 = 75

average = (grade_1+grade_2+grade_3) /3
print (average)

first_name = "Razi"
last_name = "Ashakr"
Mail = first_name + "." + last_name + "@gmail.com"
print (Mail)

price_1 = 90
price_2 = 5
total = (price_1 + price_2)
print (total)

price_3 = "14$"
price_3 = price_3.replace("$", "")
price_int = int(price_3)
new_price = price_int + 5
print (f"{new_price}$")

# condition and loops exercise
#1#
full_name = "Razi Ashkar"
first_name = 'Razi'
last_name = 'Ashkar'
full_name = first_name + " " + last_name
if len(first_name) > len(last_name):
    print (f"first name {first_name} is longer than last name {last_name}")
elif len (last_name) > len(first_name):
    print (f"last name {last_name} is longer than first name {first_name}")
else:
    print (f"first name {first_name} and last name {last_name} are equal in length")

#2#
mail = "razipy@gmail.com"
if "@" in mail and "." in mail:
    print (f"{mail} is a legal email")
else:
    print (f"{mail} is not a legal email")

#3#

age = 80
if age < 18:
    print ('child')
if age > 19 and age < 60:
    print ('adult')
if age > 61 and age < 120:
    print ('senior')
#4#

num_4 = 12

for i in range (1, num_4 + 1):
    if num_4 % i == 0:
     print (f"{i} is a factor of {num_4}")

#5#
grade_exercise_cnl = 80
if grade_exercise_cnl < 55:
    print ("55")
if grade_exercise_cnl >= 60 and grade_exercise_cnl < 90:
   grade_exercise_cnl = grade_exercise_cnl + 5   
   print (f"grade is {grade_exercise_cnl}")
if grade_exercise_cnl >= 90:
   grade_exercise_cnl = grade_exercise_cnl + 10    
   print (f"grade is {grade_exercise_cnl}")

#6#
place = "tailand"
for i in range (1, len(place)):
    print (place[:i])

#7#
for i in range (0,10):
    if i % 5 == 0:
        print (f"{i} is divisible by 5")
    else:
        print (f"{i} is not divisible by 5")

#8# 
sum_for = 0
for i in range (0,11):
    sum_for = sum_for + i
    print(f"Total sum: {sum_for}")

#9#
num_for = 12
for i in range(1, num_for+1):
    j = num_for - i
    if i < j:
      print(i, j)

