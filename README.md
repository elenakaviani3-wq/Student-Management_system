"# Student-Management_system" 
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
BMI-Management-System/
│
├── person.py       # Person class and calculations
├── models.py       # SQLAlchemy database model
├── database.py     # Database connection and configuration
├── gui.py          # Tkinter graphical interface
├── emtehan.py      # Console-based application
├── bmi.db          # SQLite database (generated locally)
└── README.md       # Project documentation
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd BMI-Management-System
```

3. Install SQLAlchemy:

```bash
pip install sqlalchemy
```

Tkinter is generally included with standard Python installations.

## How to Run

To start the graphical application:

```bash
python gui.py
```

To run the console-based application:

```bash
python emtehan.py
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

## Future Improvements

- Add the ability to update existing records.
- Improve the graphical interface design.
- Add BMI category classification.
- Add graphical charts for statistical analysis.

## Author

Developed as a Python programming project to practice Object-Oriented Programming, database management, SQLAlchemy, and GUI development.
