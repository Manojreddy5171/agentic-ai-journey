seat_type = input("Select seat type: (sleeper/AC/general/luxury): ").lower()

match seat_type:
    case "sleeper":
        print(f"Sleeper coach, non AC, open barred windows")
    case "ac":
        print(f"AC coach, comfort")
    case "general":
        print(f"General Coach, Sitting")
    case "luxury":
        print(f"reclining seats or sleeper berths, climate control")
    case _:
        print(f"Invalid selection")
