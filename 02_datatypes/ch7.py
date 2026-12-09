chai_order = dict(type = "masala", size = "large", sugar = "2")
print(f"chai order is : {chai_order}")

chai_recipe = {}
chai_recipe["base"] = "black tea"
chai_recipe["liquid"] = "milk"
print(f"chai recipe base : {chai_recipe["base"]}")
print(f"chai recipe liquid : {chai_recipe["liquid"]}")
print(f"chai recipe is : {chai_recipe}")
del chai_recipe["liquid"]
print(f"chai recipe is : {chai_recipe}")

print(f"Is sugar in chai order : {"sugar" in chai_order}")

chai_order = {"type":"Ginger", "size":"medium", "sugar":1}
print(f"order details (keys) : {chai_order.keys()}")
print(f"order details (values) : {chai_order.values()}")
print(f"order details (items) : {chai_order.items()}")

last_item = chai_order.popitem()
print(f"item popped : {last_item}")

extra_spices = {"ginger":"crushed", "cardamom":"chopped"}
chai_recipe.update(extra_spices)
print(f"updated chai recipe: {chai_recipe}")

cust_note = chai_order.get("note","No Note")
print(f"customemr note is : {cust_note}")
