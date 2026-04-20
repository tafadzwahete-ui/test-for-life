# The tip calculate
bill = float(input("Enter total bill: "))
people = int(input("Enter number of people: "))
tip = bill * 0.15
total = bill + tip
per_person = total / people

print("Each person pays:", per_person)