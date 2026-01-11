import random

shopping_list = []
contacts = {}
tasks = {}
todo = []

def guessing_game():
    number = random.randint(1, 10)
    while True:
        guess = int(input("Guess (1-10): "))
        if guess == number:
            print("Correct! ")
            break
        else:
            print("Try again!")

def guessing_game_3():
    number = random.randint(1, 10)
    for i in range(1, 4):
        guess = int(input(f"Attempt {i}/3: "))
        if guess == number:
            print("You won! ")
            return
    print("Lost! Number was:", number)

def shopping():
    while True:
        print("\nShopping List: 1.Add 2.Remove 3.View 4.Exit")
        ch = input("Choose: ")
        if ch == "1":
            shopping_list.append(input("Item: "))
        elif ch == "2":
            item = input("Remove item: ")
            if item in shopping_list:
                shopping_list.remove(item)
        elif ch == "3":
            print(shopping_list)
        elif ch == "4":
            break

def phone_contacts():
    while True:
        print("\nContacts: 1.Add 2.View 3.Remove 4.Delete All 5.Exit")
        ch = input("Choose: ")
        if ch == "1":
            contacts[input("Name: ")] = input("Phone: ")
        elif ch == "2":
            print(contacts)
        elif ch == "3":
            contacts.pop(input("Name: "), None)
        elif ch == "4":
            contacts.clear()
        elif ch == "5":
            break

def simple_calculator():
    while True:
        try:
            op = input("Operation (+ - * /) or q: ").casefold()
            if op == "q":
                break
            a = int(input("A: "))
            b = int(input("B: "))
            if op == "+":
                print(a + b)
            elif op == "-":
                print(a - b)
            elif op == "*":
                print(a * b)
            elif op == "/":
                print(a / b)
            else:
                print("Invalid operation")
        except ZeroDivisionError:
            print("Division by zero error!")
        except ValueError:
            print("Enter integers only!")

def todo_simple():
    while True:
        print("\nTo-Do: 1.Add 2.View 3.Remove 4.Exit")
        ch = input("Choose: ")
        if ch == "1":
            todo.append(input("Task: "))
        elif ch == "2":
            print(todo)
        elif ch == "3":
            todo.remove(input("Task: "))
        elif ch == "4":
            break

def todo_advanced():
    while True:
        print("\nAdvanced To-Do: 1.Add 2.View 3.Remove 4.Mark Done 5.Exit")
        ch = input("Choose: ")
        if ch == "1":
            tasks[input("Task: ")] = "Pending"
        elif ch == "2":
            for t, s in tasks.items():
                print(t, "-", s)
        elif ch == "3":
            tasks.pop(input("Task: "), None)
        elif ch == "4":
            task = input("Task: ")
            if task in tasks:
                tasks[task] = "Done"
        elif ch == "5":
            break

# MAIN MENU
while True:
    print("""
----- MINI PROJECTS MENU -----
1. Guessing Game
2. Guessing Game (3 Attempts)
3. Shopping List
4. Phone Contacts
5. Calculator (with exceptions)
6. To-Do List (Simple)
7. To-Do List (Advanced)
8. Exit
""")
    choice = input("Select option: ")

    if choice == "1":
        guessing_game()
    elif choice == "2":
        guessing_game_3()
    elif choice == "3":
        shopping()
    elif choice == "4":
        phone_contacts()
    elif choice == "5":
        simple_calculator()
    elif choice == "6":
        todo_simple()
    elif choice == "7":
        todo_advanced()
    elif choice == "8":
        print("Goodbye ")
        break
    else:
        print("Invalid choice!")
