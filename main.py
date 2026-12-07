from user import User

users = []


def add_user():
    user_id = input("User ID: ")
    name = input("User name: ")
    age = int(input("Age: "))
    steps = int(input("Daily steps: "))

    for user in users:
        if user.user_id == user_id:
            print("This ID already exists!")
            return

    if age <= 0 or steps < 0:
        print("Invalid information!")
        return

    user = User(user_id, name, age, steps)
    users.append(user)

    print("User added successfully!")


def show_users():
    if not users:
        print("User list is empty!")
        return

    for user in users:
        print(user.display())


def search_user():
    user_id = input("Enter User ID: ")

    for user in users:
        if user.user_id == user_id:
            print("User found!")
            print(user.display())
            return

    print("User not found!")
    
def count_users():
    print(f"Total users: {len(users)}")


def calculate_average_steps():
    if not users:
        print("No users available!")
        return

    average = sum(user.steps for user in users) / len(users)
    print(f"Average steps: {average:.2f}")
    
def check_activity_level():
    if not users:
        print("No users available!")
        return

    for user in users:
        if user.steps >= 10000:
            level = "High"
        elif user.steps >= 5000:
            level = "Medium"
        else:
            level = "Low"

        print(f"{user.name}: {level} activity")


def menu():
    while True:
        print("\n===== MOBILE FITNESS SYSTEM =====")
        print("1. Add user")
        print("2. Show users")
        print("3. Search user")
        print("4. Average steps")
        print("5. Check activity level")
        print("6. Count users")
        print("0. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_user()
        elif choice == "2":
            show_users()
        elif choice == "3":
            search_user()
        elif choice == "4":
            calculate_average_steps()
        elif choice == "5":
            check_activity_level()
        elif choice == "6":
            count_users()
        elif choice == "0":
            print("Program finished.")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    menu()