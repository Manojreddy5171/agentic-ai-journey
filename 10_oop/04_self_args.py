class Chaicup:
    Size = 150 #ml

    def describe(self):   #it actually references the size and says that the size is in Ml
        return f"A {self.Size} ml chai"


cup = Chaicup()
print(cup.describe())
print(Chaicup.describe(cup))

cup_two = Chaicup()
cup_two.Size = 200
print(Chaicup.describe(cup_two))     #it calls reference
