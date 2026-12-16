class Chai:
    temperature = "Hot"
    strength = "Strong"


Cutting_chai = Chai()
print(Cutting_chai.temperature)
Cutting_chai.size = "Small"
Cutting_chai.temperature = "Mild"
print(f"Cup size is: {Cutting_chai.size}")
print(f"After changing : {Cutting_chai.temperature}")
print(f"Direct look into class Chai : {Chai.temperature}")

del Cutting_chai.temperature
print(f"Temperature after deleting {Cutting_chai.temperature}") #Takes the value from the main class even the temperature is deleted



del Cutting_chai.size
print(Cutting_chai.size)       #Gives error as size isn't present in the main class and we have deleted
