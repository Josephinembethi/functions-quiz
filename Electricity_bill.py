def calculate_electricity_bill(units):
    if units>300:
        bill=25*units
    elif units>100:
        bill=20*units
    else:
        bill=15*units
        return units,bill
units=int(input("Enter the amount of units consumed:"))

units,bill=calculate_electricity_bill(units) 
#output

print("Units consumed",units)
print("total bill",bill)