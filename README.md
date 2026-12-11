# BMI Management System

A Python-based application that allows users to register people, calculate their Body Mass Index (BMI), and manage personal information using a graphical user interface.

## Features

- Register people with personal information.
- Calculate age based on birth year.
- Calculate Body Mass Index (BMI).
- Store personal information in an SQLite database.
- Display all registered people in a table.
- Remove registered records.
- Calculate statistical information, including:
  - Average height and weight.
  - Maximum height and weight.
  - Minimum height and weight.
- Input validation and error handling.

## Technologies Used

- **Python** – Main programming language.
- **Tkinter** – Graphical User Interface (GUI).
- **SQLAlchemy** – Object Relational Mapping (ORM) and database management.
- **SQLite** – Database.
- **Object-Oriented Programming (OOP)** – Application structure.

## Project Structure

```text
Student-Management_system/
│
├── person.py
├── models.py
├── database.py
├── gui.py
├── console_base.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/elenakaviani3-wq/Student-Management_system.git
```

2. Navigate to the project directory:

```bash
cd Student-Management_system
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

**Windows:**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

5. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

To start the graphical application:

```bash
python gui.py
```

To run the console-based application:

```bash
python console_base.py
```

## Database

The application uses SQLite to store personal information, including:

- First name
- Last name
- Birth year
- Height
- Weight
- BMI

The database and its tables are initialized automatically when the application starts.

## Author

Developed by Elen Kaviani as a Python programming project to practice Object-Oriented Programming, database management, SQLAlchemy, and GUI development.
