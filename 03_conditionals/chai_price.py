cup_size = input("Enter cup size : Small/Medium/large : ").lower()

if cup_size == "small":
    print(f"Cup size : {cup_size}, Cost : 10/-")
elif cup_size == "medium":
    print(f"Cup size : {cup_size}, Cost : 15/-")
elif cup_size == "large":
    print(f"Cup size : {cup_size}, Cost : 20/-")
else:
    print(f"Unknown cup size")
