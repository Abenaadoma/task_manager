#Ask user to input their purchase amount as float
purchase_amount = float(input("How much did you buy?\n"))
#if the purchase is 100 cedis or more apply 20% discount and print amount to pay
if purchase_amount >= 100:
    discount = 0.2 * purchase_amount 
    amount_to_pay = purchase_amount - discount
    print(f"You have to pay: {amount_to_pay}")
 #if the purchase is 50 cedis or more apply 10% discount and print amount to pay
elif  purchase_amount >= 50:
    discount = 0.1 * purchase_amount
    amount_to_pay = purchase_amount - discount
    print(f"You have to pay: {amount_to_pay}")
#if the purchase is less than 50 cedis apply no discount and print amount to pay
else:
    print(f"You have to pay: {purchase_amount}")



