def make_chai():
    return "Here is masala chai"

return_value = make_chai()
print(return_value)


def make_chaiemp():
    pass
print(make_chaiemp())


# return only one
def sold_cups():
    return 120
total = sold_cups()
print(total)


def chai_status(cups_left):
    if cups_left is 0:
        return "Sorry! chai over"
    return "Chai is ready"

print(chai_status(0))
print(chai_status(2))


def chai_report():
    return 100,20   #sold, remaining
sold, remaining = chai_report()
print("sold:", sold)
print("Remaining: ", remaining)
