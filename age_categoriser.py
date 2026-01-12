year_of_birth=int(input("Enter the year of birth:"))
current_year=int(input("Enter the current year:"))
def  Calculate_age(current_year,year_of_birth):
    age=current_year-year_of_birth
    if age<12:
        Category="Child"

    elif 13 <age< 19:
        Category="Teenager"
    elif 20 <age<59:
        Category="Adult"
    else:
        Category="Senior citizen"
    return age,Category
age,Category=Calculate_age(current_year,year_of_birth)

#output
print("current year",current_year)
print("year of birth",year_of_birth)
print("Age",age)
print("category",Category)

    
