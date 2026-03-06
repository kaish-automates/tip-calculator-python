print("Welcome to the tip calculator!")
total_bill = int(input("What was the total bill? $"))
tip_percent = int(input("How much tip would you like to give? 10, 12, or 15? "))
no_of_people = int(input("How many people to split the bill?"))

x = total_bill * round(tip_percent / 100 , 2)
y = (x + total_bill) / no_of_people

print(f"Each person should pay: ${y}")