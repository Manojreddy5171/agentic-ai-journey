def pure_chai(cups):
    return cups *10

pure= pure_chai(2)

print(f"Pure: {pure}")

total_chai = 0 
def impure_chai(cups):
    global total_chai
    total_chai += cupsear

impure_chai(2)
print(f"total chai= {total_chai}")


def pour_chai(n):
    print(f"Cups remaining: {n}")
    if n == 0:
        return "all cups poured"
    return pour_chai(n-1)
print(pour_chai(4))

chai_types = ["ginger", "lemon", "kadak", "green", "kadak"]
print(list(enumerate(chai_types)))
strong_chai = list(filter(lambda chai:chai!= "kadak", chai_types))
print(strong_chai)

