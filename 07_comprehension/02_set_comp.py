favorite_chais = {
    "masala chai" : ["ginger", "cardamom", "clove"],
    "Elachi chai" : ["cardamom", "milk"],

    "spicy chai" : ["ginger", "black pepper", "clove"], 
}

unigue = {chai for chai in favorite_chais}
print(unigue)
unigue = {chai for chai in favorite_chais if len(chai)<8}
print(unigue)
unigue_spices = {spices for ingredients in favorite_chais.values()
                 for spices in ingredients}
print(unigue_spices)
