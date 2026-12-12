#Jeanae Teal
#11/08/26
#P2HW1
#travel expense calculation

#Travel Expense Calculator

print("This program calculates and displays travel expenses")
print()

#Get travel budget
initial_budget =float(input("Enter your travel budget: "))
print()

#Get your travel destination
destination = input("Enter your travel destination: ")
print()

#Get estimiated fuel expenses
fuel = float(input("How much do you think you will spend on gas? "))
print()

#Get accommodation expenses
accommodation = float(input("Approximately, how much will you need for accomodation/hotel? "))
print()

#Get food expenses 
food = float(input("Lastly, how much do you need for food? "))
print()

#Calculate remaining balance
remaining_balance = initial_budget - fuel - accommodation - food

#Display travel expenses
print("\n---------------------Travel Expenses-----------------------")

print(f"{'Location:':<20}{destination}")
print(f"{'Initial Budget:':<20}${initial_budget:.2f}")
print(f"{'Fuel:':<20}${fuel:.2f}")
print(f"{'Accommodation:':<20}${accommodation:.2f}")
print(f"{'Food:':<20}${food:.2f}")

print("-----------------------------------------------------\n")

#Display remaining balance
print(f"Remaining Balance: ${remaining_balance:.2f}")
