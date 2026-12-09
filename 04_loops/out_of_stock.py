flavours = ["Ginger", "Out of stock", "lemon", "Discontinued", "tulasi"]

for flavour in flavours:
    if flavour == "Out of stock":
        continue    
    if flavour == "Discontinued":
        break
    print (f"{flavour} item found")
print("Os found")
