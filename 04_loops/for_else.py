staff = [("Manoj", 24), ("Shiva", 23), ("Vijay",12)]
for name,age in staff:
    if age > 18:
        print(f"{name} is eligible for staff as age is {age}")
        break
else:
    print(f"No one is eligible to manage the staff")
