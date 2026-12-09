maasala_spices = ("cardamom", "cloves", "cinemon")

(spice1, spice2, spice3) =  maasala_spices

print(f"main masala : {spice1}, {spice2}, {spice3}")


ginger_ratio, cardamom_ratio = 2, 1
print(f"ginger ratio : {ginger_ratio}, cardamom ratio : {cardamom_ratio}")

ginger_ratio, cardamom_ratio = cardamom_ratio, ginger_ratio
print(f"ginger ratio : {ginger_ratio}, cardamom ratio : {cardamom_ratio}")


ingredients = ["water", "milk", "black tea"]
print(f"ingredients are : {ingredients}")

ingredients.append("sugar")
print(f"ingredients are : {ingredients}")

ingredients.remove("milk")
print(f"ingredients are : {ingredients}")

spice_options = ["ginger", "cardamom"]
chai_ingredients = ["water", "milk"]

chai_ingredients.extend(spice_options)
print(f"chai : {chai_ingredients}")

chai_ingredients.insert(2, "Black tea")
print(f"chai : {chai_ingredients}")

last_added = chai_ingredients.pop()
print(f"last added: {last_added}")
print(f"chai : {chai_ingredients}")

chai_ingredients.reverse()
print(f"chai : {chai_ingredients}")

chai_ingredients.sort()
print(f"chai : {chai_ingredients}")

sugar_levels = [1,2,3,4,5]
print(f"Maximum sugar levels : {max(sugar_levels)}")
print(f"Maximum sugar levels : {min(sugar_levels)}")


base_liquid = ["water", "milk"]
extra_flavour = ["ginger"]
full_liquid_mix = base_liquid + extra_flavour
print(f"Full Liquid Mix : {full_liquid_mix}")


strong_brew = ["Black tea"] * 3
print(f"Strong brew : {strong_brew}")

raw_spice_data = bytearray(b"CINNEMON")
print(f"raw spice data : {raw_spice_data}")
raw_spice_data = raw_spice_data.replace(b"CINNE", b"CARDA")
print(f"raw spice data : {raw_spice_data}")
