
rate = 5
units = int(input("Enter units consumed: "))

total = units * rate

# Display the result
print("Units Consumed:", units)
print("Total Bill: ₹", total)

#updation of code
if total > 1000:
    discount = total * 0.10
    final_bill = total - discount
    print("Discount Applied: ₹", discount)
    print("Final Bill: ₹", final_bill)
else:
    print("No discount applied.")
