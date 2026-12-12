#Jeanae Teal
#11/08/26
#P2HW2
#travel expense calculation

#Store grades in a list
#Display the results

print("This program calculates and displays test grades")
print()

#Get grades for tests 
module1 = float(input("Enter grade for Module 1: "))
module2 = float(input("Enter grade for Module 2: "))
module3 = float(input("Enter grade for Module 3: "))
module4 = float(input("Enter grade for Module 4: "))
module5 = float(input("Enter grade for Module 5: "))
module6 = float(input("Enter grade for Module 6: "))

print()

#Store grades in a list
grades = [module1, module2, module3, module4, module5, module6]
print()

#Calculate required results
lowest_grade = min(grades)
highest_grade = max(grades)
sum_grades = sum(grades)
average = sum_grades / len(grades)


#Display Results
print("---------------------Results-----------------------")

print(f"{'Lowest Grade:':<20}{lowest_grade:.1f}")
print(f"{'Highest Grade:':<20}{highest_grade:.1f}")
print(f"{'Sum of Grades:':<20}{sum_grades:.1f}")
print(f"{'Average:':<20}{average:.2f}")

print("-----------------------------------------------------\n")

