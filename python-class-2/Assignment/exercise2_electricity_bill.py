  #Exercise2

#Electricity Bill Calculation
customer_name = input("Enter customer name: ")
meter_number = input("Enter meter number: ")
units_consumed = float(input("Enter units consumed: "))
cost_per_unit = float(input("Enter cost per unit: "))

#Display
units_consumed = int(units_consumed)
cost_per_unit = float(cost_per_unit)
total_cost = units_consumed * cost_per_unit

#Output
print("\n--- Electricity Bill ---")
print("Customer Name:", customer_name)
print("Meter Number:", meter_number)
print("Units Consumed:", units_consumed)
print("Cost Per Unit:", cost_per_unit)
print("Total Cost:", total_cost)
