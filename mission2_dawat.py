# Dui pokkher dawat-er list o hall-er tottho
groom_side = ["Rahim Chacha", "Karim Mama", "Sumi Khala", "Jamal Bhai", "Rahim Chacha", "Nasir Sir"]
bride_side = ["Sumi Khala", "Nasir Sir", "Rubi Apa", "Tanvir", "Rubi Apa"]
hall = ("Shapla Community Center", 25)
plate_price = 350


# 1. Ekadhikbar thaka namgulo set hishebe return korar function
def find_duplicates(lst):
    seen = set()
    duplicates = set()
    for name in lst:
        if name in seen:
            duplicates.add(name)
        else:
            seen.add(name)
    return duplicates


# 2. Duplicate bad diye namgulo sajano list hishebe return korar function
def clean(lst):
    return sorted(set(lst))


# 7. Mot otithi songkha ber korar function (default parameter: per_card=4)
def total_guests(cards, per_card=4):
    return cards * per_card


# Duplicate o sajano list ber kora
print("Borpokkher duplicate nam :", find_duplicates(groom_side))
print("Konepokkher duplicate nam :", find_duplicates(bride_side))

clean_groom = clean(groom_side)
clean_bride = clean(bride_side)
print("Borpokkher sajano list  :", clean_groom)
print("Konepokkher sajano list  :", clean_bride)

# 3. Set operation-er jonno dui pokkher set toiri
groom_set = set(clean_groom)
bride_set = set(clean_bride)

# 4. Mot card (Union)
all_cards = groom_set.union(bride_set)
# 5. Dui pokkheri atmiyo (Intersection)
mutual_relatives = groom_set.intersection(bride_set)
# 6. Shudhu borpokkho o shudhu konepokkho (Difference)
only_groom = groom_set.difference(bride_set)
only_bride = bride_set.difference(groom_set)

print("\n" + "=" * 46)
print("          CARD O ATMIYER HISAB")
print("=" * 46)
print(f"Mot card lagbe          : {len(all_cards)} ti")
print(f"Sobar nam (sajano)      : {sorted(all_cards)}")
print(f"Dui pokkheri atmiyo     : {mutual_relatives}")
print(f"Shudhu borpokkher atmiyo: {only_groom}")
print(f"Shudhu konepokkher atmiyo: {only_bride}")

# Otithi o hall-er seat hisab
guests = total_guests(len(all_cards))

# 8. Tuple unpacking
name, capacity = hall

print("\n" + "=" * 46)
print("          HALL O KHABARER HISAB")
print("=" * 46)
print(f"Hall-er nam             : {name}")
print(f"Hall-er dharankhomota   : {capacity} jon")
print(f"Mot somvabbo otithi     : {guests} jon")

if guests > capacity:
    extra = guests - capacity
    print(f"Sotorkota               : Hall-er seat-er cheye {extra} jon otithi beshi hocche!")
else:
    empty = capacity - guests
    print(f"Khali seat              : {empty} ti")

# 9. Khabarer mot khoroch
total_food_cost = guests * plate_price
print(f"Khabarer mot khoroch    : Tk {total_food_cost}")
print("=" * 46)

# --- Tuple poribortoner cheshta ---
# hall[1] = 30
# Eti run korle TypeError: 'tuple' object does not support item assignment error ashbe.
# Karon Python-e tuple holo immutable (oporibortonsheel), orthat ekbar toiri hoye gele
# er vitorer kono man bodlano, jog kora ba muche fela jay na.