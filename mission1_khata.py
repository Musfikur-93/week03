# 1. Baki jog korar function
def add_due(khata, name, amount):
    if amount <= 0:
        return "Takar poriman 0-er beshi hote hobe"
    if name in khata:
        khata[name] += amount
    else:
        khata[name] = amount
    return khata[name]


# 2. Baki shodh korar function (default parameter: amount=None)
def pay(khata, name, amount=None):
    if amount is not None and amount <= 0:
        return "Takar poriman 0-er beshi hote hobe"
    if name not in khata:
        return None
    if amount is None:
        del khata[name]
        return 0

    if amount >= khata[name]:
        change = amount - khata[name]
        del khata[name]
        return change
    else:
        khata[name] -= amount
        return 0


# 3. Sobar mot baki ber korar function
def total_due(khata):
    total = 0
    for amount in khata.values():
        total += amount
    return total


# 4. Sobcheye beshi baki kar, ta tuple akare ber korar function
def top_debtor(khata):
    if not khata:
        return None
    top_name = ""
    top_amount = -1
    for name, amount in khata.items():
        if amount > top_amount:
            top_amount = amount
            top_name = name
    return (top_name, top_amount)


# 5. Sobar nam o baki print korar function (shudhu ekhanei print ache)
def report(khata):
    print("\n" + "=" * 38)
    print("       MUDI DOKANER BAKIR KHATA")
    print("=" * 38)
    if not khata:
        print("Khatay kono baki nei.")
    else:
        print(f"{'Customer-er Nam':<18} {'Baki (Taka)'}")
        print("-" * 38)
        for name, amount in khata.items():
            print(f"{name:<18} Tk {amount}")
        print("-" * 38)
        print(f"Mot Baki         : Tk {total_due(khata)}")
        top = top_debtor(khata)
        print(f"Sorbochcho Baki  : {top[0]} (Tk {top[1]})")
    print("=" * 38)


# 6. Ek sathe joto khushi baki jog korar function (*args bebohar kore)
def add_many(khata, *entries):
    results = []
    for name, amount in entries:
        results.append(add_due(khata, name, amount))
    return results


# --- Program Test ---
khata = {}

# Ek call-e ekadhik baki jog
add_many(khata, ("Rahim", 500), ("Karim", 1200), ("Sumi", 450))
add_due(khata, "Rahim", 200)
report(khata)

# Baki shodher bivinno dhap
print("Karim 1500 dilo, ferot:", pay(khata, "Karim", 1500))
print("Rahim purota shodh korlo, ferot:", pay(khata, "Rahim"))
print("Sumi 250 dilo, ferot:", pay(khata, "Sumi", 250))
print("Hasan (khatay nei):", pay(khata, "Hasan", 100))
print("Vul taka:", pay(khata, "Sumi", -10))

report(khata)