def hello():
    print("Welcome !")
    order = yield
    while True:
        print(f"Fillint {order}")
        order = yield
chai = hello()
next(chai)
chai.send("Masala chai")
chai.send("Lemon chai")
