def chai_del (name = "Green"):
    """This is in tripple- dual quotes"""
    name = "ginger"
    return name
print(chai_del.__doc__)
print(chai_del.__name__)


help(len)

def generate_bill (chai = 10, samosa = 20):
    """
    : params chai : No of cups (10 rupees each)
    : params samosa : No of samosa (12 rupees each)
    : return : (total amount, thank you message)
    """
    total = chai*10 + samosa*12
    return total, "Thank you! Visit again"
print(generate_bill())

def ret_mul():
    return 100, 20
sold, remaining = ret_mul()
print("sold: ", sold)
print("remaining: ", remaining)
