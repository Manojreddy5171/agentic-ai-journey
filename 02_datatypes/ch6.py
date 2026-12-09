essential_spices = {"ginger", "cardamom", "cinemon"}
optional_spicies = {"cloves","ginger", "black pepper"}

all_spices = essential_spices | optional_spicies
print(f"all spices : {all_spices}")

common_spices = essential_spices | optional_spicies
print(f"Common spices are: {common_spices}")

only_in_essential = essential_spices-optional_spicies
print(f"only in essential spices are: {only_in_essential}")


print(f"Is 'cloves' in essential spices? {'cloves' in essential_spices}")
print(f"Is 'cloves' in optional spices? {'cloves' in optional_spicies}")
