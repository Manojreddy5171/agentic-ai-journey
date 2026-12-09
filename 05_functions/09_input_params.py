# chai = "ginger chai"


# def prep_chai(order):
#     print("sugar " + chai)


# prep_chai(chai)
# print(chai)


chai = [1, 2, 3]
def edit_chai_cup(cup):
    chai[1] = 8

print(f"Before Editing: ", {chai[0], chai[1], chai[2]})
edit_chai_cup(chai)
print(f"After editing :", chai)


def make_chai(tea, milk, sugar):
    print(tea, milk, sugar)

make_chai("Lemon" , "No", "Medium")
make_chai(tea="Green" , milk="No", sugar="No")


def ing(*ingred, **extras):
    print(f"Ingredients: {ingred}")
    print(f"Extras: {extras}")
ing("Cardamom", "Cinemom", item = "Milk", Sugar = "yes")

def chai(order=[]):
    order.append("masala")
    print(order)

chai()
chai()


def chai(order = None):
    if order is None:
        order = []
    print(order)
chai()
chai()
