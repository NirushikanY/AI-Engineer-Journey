from contacts import add_contact, view_contact, search_contact, delete_contact
from utils import print_title

def main_system():

    while True:
        print_title("Welcome To Book Contact !!!")        
        print("1. Add Contact")
        print("2. View Contact")
        print("3. Delete Contact")
        print("4. Search Contact")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_contact()

        elif choice == "2":
            view_contact()

        elif choice == "3":
            delete_contact()

        elif choice == "4":
            search_contact()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")


main_system()