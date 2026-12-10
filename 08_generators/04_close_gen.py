def local_chai():
    yield "Masala Chai"
    yield "Ginger Chai"
def imported_chai():
    yield "Motcha"
    yield "Oolong"
def full_name():
    yield from local_chai()
    yield from imported_chai()
for chai in full_name():
    print(chai)


def chai_stall():
    try:
        while True:
            yield "Waiting for chai order"
    except:
        print("Stall closed, no more chai")
stall = chai_stall()
print(next(stall))
stall.close()
