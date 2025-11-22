print("Welcome to Ava's Handmade Decorated Cookies!")
Boxes_number=int(input("No. of Boxes:"))
Delivery_Charge=float(input("Delivery Charge:"))

print("\n***Triangular Cookies***")

hourly_wage=20
baking_hours=6
decorate_hourly=2
decorate_hourly_wage=25.50
cost_metarials=10
Total_Cost=((hourly_wage*baking_hours)+(decorate_hourly*decorate_hourly_wage)+cost_metarials)
profit=((hourly_wage*baking_hours)+(decorate_hourly*decorate_hourly_wage)+(cost_metarials))*0.1
print(f"Labor Cost:${(hourly_wage*baking_hours)+(decorate_hourly*decorate_hourly_wage)}")
print(f"Total Cost:${(hourly_wage*baking_hours)+(decorate_hourly*decorate_hourly_wage)+cost_metarials}")
print(f"Charge for Order:${Total_Cost+profit+Delivery_Charge}")

print("\n***Oval Cookies***")

hourly_wage=20
baking_hours=7
decorate_hourly=3
decorate_hourly_wage=25.50
cost_metarials=12
Total_Cost=((hourly_wage*baking_hours)+(decorate_hourly*decorate_hourly_wage)+cost_metarials)
profit=((hourly_wage*baking_hours)+(decorate_hourly*decorate_hourly_wage)+(cost_metarials))*0.1
print(f"Labor Cost:${(hourly_wage*baking_hours)+(decorate_hourly*decorate_hourly_wage)}")
print(f"Total Cost:${(hourly_wage*baking_hours)+(decorate_hourly*decorate_hourly_wage)+cost_metarials}")
print(f"Charge for Order:${Total_Cost+profit+Delivery_Charge}")

print("\n***Square Cookies***")

hourly_wage=20
baking_hours=5
decorate_hourly=4
decorate_hourly_wage=25.50
cost_metarials=13
Total_Cost=((hourly_wage*baking_hours)+(decorate_hourly*decorate_hourly_wage)+cost_metarials)
profit=((hourly_wage*baking_hours)+(decorate_hourly*decorate_hourly_wage)+(cost_metarials))*0.1
print(f"Labor Cost:${(hourly_wage*baking_hours)+(decorate_hourly*decorate_hourly_wage)}")
print(f"Total Cost:${(hourly_wage*baking_hours)+(decorate_hourly*decorate_hourly_wage)+cost_metarials}")
print(f"Charge for Order:${Total_Cost+profit+Delivery_Charge}")