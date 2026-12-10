
def display_menu():
    print("""Contact Book Menu:
1. Add Contact
2. View Contact
3. Edit Contact
4. Delete Contact
5. List All Contacts
6. Exit""")


def add_contact(contact_book):
    name = input()

    if name in contact_book:
        print("Contact already exists!")
        return

    phone = input()
    email = input()
    address = input()

    contact_book[name] = {
        "phone": phone,
        "email": email,
        "address": address
    }

    print("Contact added successfully!")


def view_contact(contact_book):
    name = input()

    if name in contact_book:
        contact = contact_book[name]

        print(f"Name: {name}")
        print(f"Phone: {contact['phone']}")
        print(f"Email: {contact['email']}")
        print(f"Address: {contact['address']}")

    if name not in contact_book:
        print("Contact not found!")


def edit_contact(contact_book):
    name = input()

    if name not in contact_book:
        print("Contact not found!")
        return

    contact = contact_book[name]

    new_phone = input()
    new_email = input()
    new_address = input()

    if new_phone:
        contact["phone"] = new_phone

    if new_email:
        contact["email"] = new_email

    if new_address:
        contact["address"] = new_address

    print("Contact updated successfully!")


def delete_contact(contact_book):
    name = input()

    if name not in contact_book:
        print("Contact not found!")
    else:
        del contact_book[name]
        print("Contact deleted successfully!")


def list_all_contacts(contact_book):
    if len(contact_book) == 0:
        print("No contacts available.")
        return

    for name, contact in contact_book.items():
        print(f"Name: {name}")
        print(f"Phone: {contact['phone']}")
        print(f"Email: {contact['email']}")
        print(f"Address: {contact['address']}")
        print()


contact_book = {}

while True:
    display_menu()
    choice = input()

    if choice == "1":
        add_contact(contact_book)
    elif choice == "2":
        view_contact(contact_book)
    elif choice == "3":
        edit_contact(contact_book)
    elif choice == "4":
        delete_contact(contact_book)
    elif choice == "5":
        list_all_contacts(contact_book)
    elif choice == "6":
        break
    else:
        print("Invalid choice. Please try again.")