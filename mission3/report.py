import shop_utils

orders = [
    {"id": 101, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 2},
               {"name": "Cap", "price": 200, "qty": 1}]},
    {"id": 102, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "Panjabi", "price": 1200, "qty": 1}]},
    {"id": 103, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 1},
               {"name": "Panjabi", "price": 1200, "qty": 1}]},
    {"id": 104, "customer": "Tania", "district": "Sylhet",
     "items": [{"name": "Cap", "price": 200, "qty": 3}]},
    {"id": 105, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "T-shirt", "price": 350, "qty": 4}]},
]

total_product_sales = 0
total_delivery = 0
grand_total_all = 0

product_sales = {}
district_sales = {}
customer_sales = {}
districts_set = set()

largest_order_id = None
largest_order_amount = -1

print("=" * 56)
print("              1. PROTITA ORDER-ER HISAB")
print("=" * 56)

for order in orders:
    o_id = order["id"]
    cust = order["customer"]
    dist = order["district"]

    # shop_utils module theke function call kora
    p_total = shop_utils.order_total(order)
    d_charge = shop_utils.delivery_charge(dist)
    o_grand_total = p_total + d_charge

    print(f"Order #{o_id} ({cust} - {dist}): Product = Tk {p_total}, Delivery = Tk {d_charge}, Mot = Tk {o_grand_total}")

    # Samogrik jogfol update
    total_product_sales += p_total
    total_delivery += d_charge
    grand_total_all += o_grand_total

    # Alada jela set-e jog kora
    districts_set.add(dist)

    # Jela onujayi bikri jog kora
    if dist in district_sales:
        district_sales[dist] += p_total
    else:
        district_sales[dist] = p_total

    # Customer onujayi kenakata jog kora
    if cust in customer_sales:
        customer_sales[cust] += p_total
    else:
        customer_sales[cust] = p_total

    # Sobcheye boro order ber kora
    if p_total > largest_order_amount:
        largest_order_amount = p_total
        largest_order_id = o_id

    # Loop-er vitor arekti loop chaliye protita product-er hisab jog kora
    for item in order["items"]:
        p_name = item["name"]
        qty = item["qty"]
        amount = item["price"] * qty

        if p_name in product_sales:
            product_sales[p_name]["qty"] += qty
            product_sales[p_name]["total"] += amount
        else:
            product_sales[p_name] = {"qty": qty, "total": amount}

print("\n" + "=" * 56)
print("              2. SAMOGRIK BIKRIR HISAB")
print("=" * 56)
print(f"Mot product bikri     : Tk {total_product_sales}")
print(f"Mot delivery charge   : Tk {total_delivery}")
print(f"Sob miliye adayjoggo  : Tk {grand_total_all}")

print("\n" + "=" * 56)
print("              3. PRODUCT ONUJAYI BIKRI")
print("=" * 56)
for p_name, info in product_sales.items():
    print(f"{p_name:<12}: {info['qty']} ti bikri, mot Tk {info['total']}")

print("\n" + "=" * 56)
print("              4. JELA ONUJAYI BIKRI")
print("=" * 56)
top_district = ""
top_district_amount = -1
for dist, amount in district_sales.items():
    print(f"{dist:<12}: Tk {amount}")
    if amount > top_district_amount:
        top_district_amount = amount
        top_district = dist
print(f"Sobcheye beshi bikri hoyeche: {top_district} jelay (Tk {top_district_amount})")

print("\n" + "=" * 56)
print("          5. SERA CUSTOMER O BORO ORDER-ER TOTTHO")
print("=" * 56)
top_customer = ""
top_customer_amount = -1
for cust, amount in customer_sales.items():
    if amount > top_customer_amount:
        top_customer_amount = amount
        top_customer = cust

print(f"Sobcheye valo customer : {top_customer} (mot kenakata Tk {top_customer_amount})")
print(f"Sobcheye boro order    : Order #{largest_order_id} (Tk {largest_order_amount})")
print(f"Mot alada jela        : {len(districts_set)} ti -> {districts_set}")
print("=" * 56)