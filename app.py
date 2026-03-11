# Simple User Management Application

users = []

def add_user():
    name = input("Enter user name: ")
    email = input("Enter user email: ")
    
    user = {
        "name": name,
        "email": email
    }
    
    users.append(user)
    print("User added successfully!\n")


def view_users():
    if not users:
        print("No users found.\n")
        return
    
    print("\nUser List:")
    for i, user in enumerate(users, start=1):
        print(f"{i}. Name: {user['name']} | Email: {user['email']}")
    print()


def delete_user():
    view_users()
    
    if not users:
        return
    
    try:
        index = int(input("Enter user number to delete: "))
        removed = users.pop(index - 1)
        print(f"User {removed['name']} deleted.\n")
    except:
        print("Invalid selection.\n")


def menu():
    while True:
        print("====== USER MANAGEMENT SYSTEM ======")
        print("1. Add User")
        print("2. View Users")
        print("3. Delete User")
        print("4. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            add_user()
        elif choice == "2":
            view_users()
        elif choice == "3":
            delete_user()
        elif choice == "4":
            print("Exiting application...")
            break
        else:
            print("Invalid option\n")


if __name__ == "__main__":
    menu()
