device_status = input(f"Select status (Ative/Off): ").lower()

if device_status == "active":
    temp = int(input(f"Enter temperature: "))
    if temp >= 35:
        print("Warm! High temperature")
    else:
        print("Temperature normal")
else:
    print("Device is offline")
