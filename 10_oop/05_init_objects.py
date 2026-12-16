class Chaiorder:
    def __init__(self, type__, size):
        self.type = type__
        self.size = size

    def summary(self):
        return f"{self.size} ml of {self.type} chai"


order = Chaiorder("Masala chai", 200) #order creates a new instance of the class which takes masala and 200 as arguments
print(order.summary())   

order_two = Chaiorder("Ginger chai", 150) 
print(order_two.summary())
