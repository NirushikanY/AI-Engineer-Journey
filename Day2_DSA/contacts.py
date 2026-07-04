contacts = []   # GLOBAL STORAGE (database)

def get_details():
    try:
        name = input("Enter your name: ")
        age = int(input("Enter your age: "))
        email = input("Enter your email: ")

        contact = {
            "Name": name,
            "Age": age,
            "Email": email
        }

        contacts.append(contact)

        print("Contact added successfully!")
        print(contact)

    except ValueError:
        print("Incorrect value")


def view_contact():
    if not contacts:
        print("No contacts available")
        return

    for contact in contacts:
        print(f"Name: {contact['Name']}, Age: {contact['Age']}, Email: {contact['Email']}")


def search_contact():
    name = input("Enter name to search: ")

    for contact in contacts:
        if contact["Name"].lower() == name.lower():
            print("Contact found:", contact)
            return

    print("Contact not found")


def delete_contact():
    name = input("Enter name to delete: ")

    for i, contact in enumerate(contacts):
        if contact["Name"].lower() == name.lower():
            removed_contact = contacts.pop(i)
            print(f"Contact '{removed_contact['Name']}' deleted successfully!")
            return

    print("Contact not found")


def main_system():

    while True:
        print("\n===== Book Contact =====")
        print("1. Add Contact")
        print("2. View Contact")
        print("3. Search Contact")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            get_details()

        elif choice == "2":
            view_contact()

        elif choice == "3":
            search_contact()

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")


main_system()