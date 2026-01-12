def calculate_commission(sales_amount):
    if sales_amount >= 100000:
        commission =( sales_amount * 10)/100
        remark = "Excellent Sales"
    elif sales_amount >= 50000:
        commission =( sales_amount * 7)/100
        remark = "Good Sales"
    else:
        commission =( sales_amount * 5)/100
        remark = "Needs Improvement"

    return commission, remark


# Accept input from user
sales_amount = int(input("Enter your sales amount in KES: "))

# Call the function
commission, remark = calculate_commission(sales_amount)

# Output results
print("Sales Amount (KES):", sales_amount)
print("Commission (KES):", commission)
print("Remark:", remark)
