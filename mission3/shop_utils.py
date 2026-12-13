# 1. Ekti order-er sob product-er mot dam ber korar function
def order_total(order):
    total = 0
    for item in order["items"]:
        total += item["price"] * item["qty"]
    return total


# 2. Jela onujayi delivery charge ber korar function
def delivery_charge(district):
    if district == "Dhaka":
        return 60
    else:
        return 120