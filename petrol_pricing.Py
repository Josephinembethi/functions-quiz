def calculate_fuel_cost(litres):
    if litres<50:
        cost=litres*170

    elif litres>20:
        cost=litres*175

    else:
        cost=litres*180

    return litres,cost
litres=int(input("Enter the litres consumed")  )

litres,cost=calculate_fuel_cost(litres)
#outputing
print("Litres consumed",litres)
print("Total cost",cost)