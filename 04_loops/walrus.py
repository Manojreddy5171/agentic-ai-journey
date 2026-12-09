value = 13
remainder = value%5

if remainder:
    print (f"Not completely devisible and rem is {remainder}")

value = 13
if (remainder := value % 5):
    print(f"Not div, rem is {remainder}")


cup_sizes = ["small", "medium", "large"]
print (f"available size: {cup_sizes}")
if (reqd_cup := input("Enter reqd size:")) in cup_sizes:
    print(f"serving chai of {reqd_cup} size")
else:
    print(f"Size is unavailable - {reqd_cup}")
print ("available size:", cup_sizes)

flavours = ["masala", "ginger", "green"]

while (reqd_tea := input("enter reqd flavour :").lower()) not in flavours:
    print(f"Sorry! {reqd_tea} Not available")
print (f"You choose {reqd_tea} tea")


users = [
    {"id":1, "total" : 100, "coupon":"P20"},
    {"id":2, "total" : 150, "coupon":"F10"},
    {"id":3, "total" : 80, "coupon":"P50"},
]

discount = {
    "P20" : (0.2, 0),
    "F10" : (0.5, 0),
    "P50" : (0, 10),

}

for user in users:
    percent, fixed = discount.get(user["coupon"], (0, 0))
    discounts = user ["total"] * percent + fixed
    print(f"{user['id']} paid {user['total']} and got the discount for next visit of rupees{discounts}")
