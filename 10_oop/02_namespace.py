class Chai:
    origin = "India"     #VARIABLES INSIDE THE CLASS ARE CALLED AS PROPERTIES
print(Chai.origin)

Chai.is_hot = True
print(Chai.is_hot)

#creating objectd from class Chai

masala = Chai()
print(f"Masala : {masala.origin}")
print(f"Masala : {masala.is_hot}")


#O/P Is
#India
# True
# Masala India 
# Masala True

masala.is_hot = False
print(f"Class : {Chai.is_hot}")
print(f"Masala : {masala.is_hot}")

# O/P:
# Class : True
# Masala : False

masala.flavour = "Masala"
print(f"Flavour: {masala.flavour}")
