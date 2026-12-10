def infinite_chai():
    count = 1
    while True:
        yield f"Refil #{count}"
        count+=1

refil = infinite_chai()
user = infinite_chai()

for _ in range(2):
    print(next(refil))

for _ in range(3):
    print(next(user))
