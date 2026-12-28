## Inputs we need from the user
# Total rent 
# Total food ordered for snacking
# Electricity bill
# Charge per unit
# Persons living in the flat 

## Output
# Total amount you've to pay is 

rent = float(input(("Enter your flat rent: ")))
food = int(input("Enter your monthly food ordered for snacking: "))
electricity_bill = float(input("Enter your electricity bill: "))
charge_per_unit = float(input("Enter your charge per unit: "))
persons = int(input("Enter the number of persons living in the flat: "))


total_bill = electricity_bill * charge_per_unit

output = (rent + food + total_bill) // persons
print("Each person has to pay: ", output)

