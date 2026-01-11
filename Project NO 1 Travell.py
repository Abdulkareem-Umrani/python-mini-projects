print("===== SMART TRAVEL PLANNER =====")

try:
    # CITY SELECTION
    print("\nSelect City:")
    print("1. Karachi")
    print("2. Lahore")
    print("3. Islamabad")

    city_choice = int(input("Enter choice: "))

    if city_choice == 1:
        city = "Karachi"
    elif city_choice == 2:
        city = "Lahore"
    elif city_choice == 3:
        city = "Islamabad"
    else:
        print("Invalid city selection!")
        exit()

    # TRANSPORT SELECTION
    print(f"\nAvailable Transport for {city}:")
    print("1. Bus")
    print("2. Taxi")
    print("3. Metro / Train")

    transport_choice = int(input("Enter transport choice: "))

    if transport_choice == 1:
        transport = "Bus"
        fare = 50

        time = input("Enter time slot (morning/afternoon/evening): ").casefold()
        if time == "morning" or time == "evening":

            budget = int(input("Enter your budget: "))
            if budget >= fare:
                print("Transport booked successfully!")
            else:
                print("Insufficient budget!")
                exit()
        else:
            print("Bus not available at this time!")
            exit()

    elif transport_choice == 2:
        transport = "Taxi"
        fare = 100

        time = input("Enter time slot (morning/afternoon/evening): ").casefold()

        budget = int(input("Enter your budget: "))
        if budget >= fare:
            print("Transport booked successfully!")
        else:
            print("Insufficient budget!")
            exit()

    elif transport_choice == 3:
        transport = "Metro"
        fare = 80

        time = input("Enter time slot (morning/afternoon/evening): ").casefold()
        if time == "afternoon" or time == "evening":

            budget = int(input("Enter your budget: "))
            if budget >= fare:
                print("Transport booked successfully!")
            else:
                print("Insufficient budget!")
                exit()
        else:
            print("Metro not available at this time!")
            exit()

    else:
        print("Invalid transport choice!")
        exit()

    # OPTIONAL SERVICES
    extra = input("\nDo you want extra services? (yes/no): ").casefold()
    extra_cost = 0

    if extra == "yes":
        print("\nExtra Services:")
        print("1. Meal (20)")
        print("2. Guide (30)")
        print("3. Priority Boarding (40)")

        service = int(input("Select service: "))

        if service == 1:
            extra_cost = 20
        elif service == 2:
            extra_cost = 30
        elif service == 3:
            extra_cost = 40
        else:
            print("Invalid service choice!")

    total_cost = fare + extra_cost

    print("\n===== BOOKING SUMMARY =====")
    print("City:", city)
    print("Transport:", transport)
    print("Time Slot:", time)
    print("Base Fare:", fare)
    print("Extra Cost:", extra_cost)
    print("Total Cost:", total_cost)
    print("Enjoy your trip! 🚀")

except ValueError:
    print("Invalid input! Please enter correct numeric values.")
