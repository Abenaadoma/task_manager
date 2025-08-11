#Ask user to iput their purchase amount as float
amount = float(input("Enter the amount"))
#If the purchase is 100 cedis or more apply 20% discount and print amount to pay
if amount >= 100:
    discount = amount * 0.20
    final_discount = amount - discount
    print(f"20% discount applied. amount to pay: {final_discount}")
#If the purchase is 50 cedis or more apply 10% discount and print amount to pay
elif amount >= 50:
    discount = amount * 0.10
    final_discount1 = amount - discount
    print(f"10% discount applied. amount to pay: {final_discount1}")
#If the purchase is less than 50 cedis apply no discount and print out amount to pay
else:
    print(f"no discount: you will pay {amount}")