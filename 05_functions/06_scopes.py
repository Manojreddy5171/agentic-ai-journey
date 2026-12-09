def serve_chai():
    chai_type = "masala"     #local scope
    print(f"Inside fution: {chai_type}")

chai_type = "lemon"
serve_chai()
print(f"Outside function: {chai_type}")


def chai_counter():
    chai_order = "lemon"           #enclosed scope
    def print_order():
        chai_order = "Ginger"
        print(f"inner chai order: {chai_order}")
    print_order()
    print(f"outer chai order: {chai_order}")

chai_order = "Tulsi"               #global 
chai_counter()
print(f"Global : {chai_order}")
