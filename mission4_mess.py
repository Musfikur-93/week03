import datetime

members = {
    "Rafi": {"meals": 0, "deposit": 0},
    "Niloy": {"meals": 0, "deposit": 0},
    "Sakib": {"meals": 0, "deposit": 0},
}

# Bazarer hisab tuple akare ei list-e joma hobe, jemon: ("1 Dec", "Rafi", 2400)
bazar_list = []


# 1. Meal jog korar function
def add_meal(members):
    name = input("Sodossyer nam likhun: ").strip()
    if name not in members:
        print("Ei name mess-e keu nei")
        return

    while True:
        try:
            meals = int(input("Koyta meal jog korben?: "))
            if meals <= 0:
                print("Vul input! Meal-er songkha 0-er beshi hote hobe. Abar likhun.")
            else:
                members[name]["meals"] += meals
                print(f"{name}-er {meals} ti meal jog hoyeche. (Mot meal: {members[name]['meals']})")
                break
        except ValueError:
            print("Doya kore sothik songkha likhun.")


# 2. Taka joma neyar function
def add_deposit(members):
    name = input("Sodossyer nam likhun: ").strip()
    if name not in members:
        print("Ei name mess-e keu nei")
        return

    while True:
        try:
            amount = float(input("Koto taka joma deben?: "))
            if amount <= 0:
                print("Vul input! Takar poriman 0-er beshi hote hobe. Abar likhun.")
            else:
                members[name]["deposit"] += amount
                print(f"{name}-er Tk {amount:.2f} joma hoyeche. (Mot joma: Tk {members[name]['deposit']:.2f})")
                break
        except ValueError:
            print("Doya kore sothik songkha likhun.")


# 3. Bazar khoroch jog korar function
def add_bazar(members, bazar_list):
    name = input("Ke bazar korechen?: ").strip()
    if name not in members:
        print("Ei name mess-e keu nei")
        return

    date_str = input("Tarikh likhun (jemon 1 Dec): ").strip()
    if date_str == "":
        date_str = datetime.date.today().strftime("%d %b")

    while True:
        try:
            amount = float(input("Bazar khoroch koto taka?: "))
            if amount <= 0:
                print("Vul input! Bazar khoroch 0-er beshi hote hobe. Abar likhun.")
            else:
                # tuple akare list-e jog kora
                bazar_list.append((date_str, name, amount))
                print(f"{date_str} tarikhe {name}-er Tk {amount:.2f} bazar khoroch jog hoyeche.")
                break
        except ValueError:
            print("Doya kore sothik songkha likhun.")


# 4. Meal rate ber korar function (shudhu return korbe, print korbe na)
def meal_rate(members, bazar_list):
    total_meals = 0
    for info in members.values():
        total_meals += info["meals"]

    if total_meals == 0:
        return None

    total_bazar = 0
    for item in bazar_list:
        total_bazar += item[2]

    return total_bazar / total_meals


# 5. Masher sompurno hisab print korar function
def report(members, bazar_list):
    rate = meal_rate(members, bazar_list)

    # Ektio meal jog na hole crash na kore message dekhabe
    if rate is None:
        print("Ekhono kono meal jog hoyni")
        return

    today = datetime.date.today().strftime("%d %b, %Y")

    total_meals = 0
    total_deposit = 0
    for info in members.values():
        total_meals += info["meals"]
        total_deposit += info["deposit"]

    total_bazar = 0
    for item in bazar_list:
        total_bazar += item[2]

    print("\n" + "=" * 60)
    print(f"          MESS-ER MASHER HISAB (Tarikh: {today})")
    print("=" * 60)
    print(f"Mot bazar khoroch : Tk {total_bazar:.2f}")
    print(f"Mot meal          : {total_meals}")
    print(f"Meal rate         : Tk {rate:.2f}")
    print(f"Mot joma          : Tk {total_deposit:.2f}")
    print("-" * 60)
    print(f"{'Nam':<10} {'Meal':<6} {'Joma':<12} {'Khoroch':<12} {'Balance/Obostha'}")
    print("-" * 60)

    for name, info in members.items():
        meals = info["meals"]
        deposit = info["deposit"]
        cost = meals * rate
        balance = deposit - cost

        if balance > 0:
            status = f"Ferot pabe Tk {balance:.2f}"
        elif balance < 0:
            status = f"Dite hobe Tk {abs(balance):.2f}"
        else:
            status = "Soman (Tk 0.00)"

        print(f"{name:<10} {meals:<6} Tk {deposit:<9.2f} Tk {cost:<9.2f} {status}")

    print("=" * 60)
    if bazar_list:
        print("Bazarer talika:")
        for b_date, shopper, b_amount in bazar_list:
            print(f"  - {b_date}: {shopper} (Tk {b_amount:.2f})")
        print("=" * 60)


# Main Menu (while loop)
while True:
    print("\n=== MESS-ER MEAL MANAGER ===")
    print("1. Meal jog")
    print("2. Taka joma")
    print("3. Bazar khoroch")
    print("4. Masher hisab")
    print("5. Ber how")

    choice = input("Apnar option likhun (1-5): ").strip()

    if choice == "1":
        add_meal(members)
    elif choice == "2":
        add_deposit(members)
    elif choice == "3":
        add_bazar(members, bazar_list)
    elif choice == "4":
        report(members, bazar_list)
    elif choice == "5":
        print("Program theke ber hoye asha holo. Dhonnobad!")
        break
    else:
        print("Sothik option din (1 theke 5).")