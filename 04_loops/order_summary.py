names = ["manoj", "shva", "prasanna", "harnitha", "hyma"]
bills = [50,70,45,85,52]

for name, amount in zip(names, bills):
    print(f"{name} paid {amount}/- rupees")
