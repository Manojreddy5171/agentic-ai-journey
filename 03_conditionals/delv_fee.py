order_amt = int(input("Enter order amount: "))
delivery_fee = 0 if order_amt>300 else 30
print(f"delivery fee is: {delivery_fee}")
