# Contact Book

A simple command-line Contact Book application built with Python. It allows users to manage contact information through an interactive menu.

## Features

- **Add Contact:** Add a new contact with a name, phone number, email address, and physical address.
- **View Contact:** Display the details of a specific contact.
- **Edit Contact:** Update existing contact information.
- **Delete Contact:** Remove a contact from the contact book.
- **List All Contacts:** Display all saved contacts.
- **Exit:** Close the application.

## Technologies Used

- Python 3
- Python Dictionaries
- Conditional Statements
- Functions
- Loops
- User Input and Output

## Project Structure

```text
ContactBook/
│
├── contactbook.py
└── README.md
```

## Requirements

- Python 3 installed on your computer.

No external Python libraries are required.

## How to Run

1. Clone this repository:

   ```bash
   git clone https://github.com/Amaina2/ContactBook.git
   ```

2. Navigate to the project directory:

   ```bash
   cd ContactBook
   ```

3. Run the application:

   ```bash
   python contactbook.py
   ```

## How It Works

The application displays a menu that allows users to select different contact management operations.

Contacts are stored using a Python dictionary, where each contact's name serves as the key and their phone number, email, and address are stored as values in a nested dictionary.

Users can interact with the application by entering the corresponding menu option.

## Current Limitations

- Contact information is stored in memory and is lost when the application closes.
- Contact names must be unique.
- The application runs entirely in the command line.

## Future Improvements

- Add persistent storage using SQLite.
- Implement input validation.
- Add a graphical user interface.
- Allow users to search for contacts.

## Author

**Austin Maina**

- GitHub: [Amaina2](https://github.com/Amaina2)

---

*This project was developed as part of my Python programming practice and portfolio development.*