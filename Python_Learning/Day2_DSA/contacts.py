contacts = []   # GLOBAL STORAGE (database)

def add_contact():
    try:
        name = input("Enter your name: ")
        age = int(input("Enter your age: "))
        email = input("Enter your email: ")

        contact = {
            "name": name,
            "age": age,
            "email": email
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


