#Strings
chai_type = "ginger"
Cust_name = "ASDF"

print(f"customer name: {Cust_name} : {chai_type} tea please")

chai_type = "Aromatic and Bold More"
Cust_name = "pieoop"
print(f"customer name: {Cust_name} : {chai_type} tea please")
print(f"chai first name : {chai_type[::-1]}")


label_text = "chai spêcial"
encoded_label = label_text.encode("utf-8")
print(f"Label text : {label_text}")
print(f"Encoded label : {encoded_label}")
decoded_label = encoded_label.decode("utf-8")
print(f"Decoded label: {decoded_label}")
