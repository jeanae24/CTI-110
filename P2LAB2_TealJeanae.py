#Jeanae Teal
#11/08/26
#P2LAB2
#Using Dictionaries

cars = {'Camaro': 18.21, 'Prius': 52.36, 'Model S':110, 'Silverado': 26}

#Get keys from dict
cars_keys = cars.keys()

print(cars_keys)

print(*cars_keys, sep =", ")

print()

#Get a car from user
car_name = input("Enter a car to see its mpg: ")

print()

#Get mpg for the given car
car_mpg = cars[car_name]


print(f"The {car_name} gets {car_mpg} miles per gallon.")

print()

#Get miles from user
miles_driven = float(input(f"How many miles will drive the {car_name}?"))

print()

#Calculate 
gallons_needed = miles_driven/car_mpg

#Display results
print(f"{gallons_needed:.2f} gallon(s) of gas are needed to drive the {car_name} {miles_driven} miles")

print()
