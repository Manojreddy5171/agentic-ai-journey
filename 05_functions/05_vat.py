def add_vat (price, vat_rate):
    return price * (100 + vat_rate) / 100
amount = [100, 200, 300]
for price in amount:
    final_amt = add_vat(price, 10)
    print(f"Original amount is {price}, Final amount after VAT is {final_amt}")
