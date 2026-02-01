house_rent =int(input("enter the flat rent:"))
snack_cost = int(input("the total snacks cost:"))
electricity_units_spend =int(input("the totals units of electricity  spend:"))
charge_per_unit =int(input("the charge per unit of electricty:"))
total_person =int(input("enter the no. of persons living in room or flat="))

electricity = electricity_units_spend*charge_per_unit
one_person_rent =(house_rent+snack_cost+electricity)//total_person
print("each person will pay =",one_person_rent)