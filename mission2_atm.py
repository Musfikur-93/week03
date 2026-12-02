balance = 25000
correct_pin = "1234"
attempts = 3
pin_verified = False

# 1. Check PIN using a while loop
while attempts > 0:
    pin = input("Enter your PIN: ")

    if pin == correct_pin:
        pin_verified = True
        print("PIN verified! Welcome.\n")
        break
    else:
        attempts -= 1
        if attempts > 0:
            print(f"Incorrect PIN! You have {attempts} attempt(s) left.")
        else:
            print("Your card is blocked.")

# 2. Proceed to withdrawal if PIN is verified
if pin_verified:
    while True:
        amount = int(input("Enter amount to withdraw (enter 0 to cancel): "))

        if amount == 0:
            print("Transaction cancelled.")
            break
        elif amount < 0:
            print("Amount cannot be negative. Please try again.")
        elif amount > balance:
            print(f"Insufficient balance! Your balance is BDT {balance}. Please try again.")
        elif amount > 20000:
            print("Maximum withdrawal limit is BDT 20,000 at a time. Please try again.")
        elif amount % 500 != 0:
            print("Only multiples of BDT 500 can be withdrawn (e.g., 500, 1000, 1500). Please try again.")
        else:
            # 7. Calculate notes using // and %
            note_1000 = amount // 1000
            remaining = amount % 1000
            note_500 = remaining // 500

            balance -= amount

            # 8. Print receipt using f-string
            print("\n" + "=" * 38)
            print("         ATM TRANSACTION RECEIPT")
            print("=" * 38)
            print(f"Withdrawn Amount  : BDT {amount}")
            print(f"BDT 1000 Notes    : {note_1000}")
            print(f"BDT 500 Notes     : {note_500}")
            print("-" * 38)
            print(f"Remaining Balance : BDT {balance}")
            print("=" * 38)
            break