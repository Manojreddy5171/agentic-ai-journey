def serve_chai():
    yield "Cup 1: Masala chai"
    yield "Cup 2: Ginger chai"
    yield "Cup 3: Lemon chai"

stall = serve_chai()
print(next(stall))
print(next(stall))
print(next(stall))
