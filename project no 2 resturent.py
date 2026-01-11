# Smart Restaurant Ordering System

menu = {
    "Fast Food": {"Burger": 150, "Pizza": 300},
    "BBQ": {"Tikka": 200, "Boti": 250},
    "Chinese": {"Chowmein": 180, "Fried Rice": 220}
}

total_day_sales = 0

while True:
    print("\nWelcome to Smart Restaurant Ordering System")
    print("Please follow the steps to place your order.\n")

    # ---------------- Food Category Selection ----------------
    while True:
        print("Select Food Category:")
        print("1 → Fast Food")
        print("2 → BBQ")
        print("3 → Chinese")

        try:
            category_choice = int(input("Enter choice: "))
            if category_choice == 1:
                category = "Fast Food"
                break
            elif category_choice == 2:
                category = "BBQ"
                break
            elif category_choice == 3:
                category = "Chinese"
                break
            else:
                print("❌ Invalid category. Please try again.\n")
        except ValueError:
            print("❌ Please enter a valid number.\n")

    # ---------------- Item Selection (Nested if) ----------------
    while True:
        print(f"\nSelect Item from {category}:")
        items = list(menu[category].keys())

        for i in range(len(items)):
            print(f"{i+1} → {items[i]} ({menu[category][items[i]]})")

        try:
            item_choice = int(input("Enter choice: "))
            if 1 <= item_choice <= len(items):
                item_name = items[item_choice - 1]
                item_price = menu[category][item_name]
                break
            else:
                print("❌ Invalid item. Try again.\n")
        except ValueError:
            print("❌ Please enter a valid number.\n")

    # ---------------- Quantity Input ----------------
    while True:
        try:
            quantity = int(input("\nEnter quantity: "))
            if quantity > 0:
                break
            else:
                print("❌ Quantity must be greater than 0.\n")
        except ValueError:
            print("❌ Please enter a valid number.\n")

    subtotal = item_price * quantity

    # ---------------- Add-Ons Selection ----------------
    add_on_name = "None"
    add_on_cost = 0

    add_on = input("\nDo you want add-ons? (yes/no): ").lower()

    if add_on == "yes":
        while True:
            print("\nAdd-On Options:")
            print("1 → Extra Cheese (50)")
            print("2 → Drink (60)")
            print("3 → Both")

            try:
                add_choice = int(input("Enter choice: "))
                if add_choice == 1:
                    add_on_name = "Extra Cheese"
                    add_on_cost = 50
                    break
                elif add_choice == 2:
                    add_on_name = "Drink"
                    add_on_cost = 60
                    break
                elif add_choice == 3:
                    add_on_name = "Extra Cheese + Drink"
                    add_on_cost = 110
                    break
                else:
                    print("❌ Invalid add-on choice.\n")
            except ValueError:
                print("❌ Please enter a valid number.\n")

    # ---------------- Grand Total ----------------
    grand_total = subtotal + add_on_cost
    total_day_sales += grand_total

    # ---------------- Final Bill Output ----------------
    print("\n----- Order Summary -----")
    print(f"Food Category : {category}")
    print(f"Item          : {item_name}")
    print(f"Price         : {item_price}")
    print(f"Quantity      : {quantity}")
    print(f"Subtotal      : {subtotal}")
    print(f"Add-ons       : {add_on_name}")
    print(f"Add-on Cost   : {add_on_cost}")
    print("--------------------------")
    print(f"Grand Total   : {grand_total}")
    print("Thank you for ordering!")

    # ---------------- Another Order ----------------
    again = input("\nDo you want to place another order? (yes/no): ").lower()
    if again != "yes":
        print(f"\nTotal Day Sales: {total_day_sales}")
        print("System Closed. Have a nice day!")
        break
