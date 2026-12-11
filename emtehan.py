# Import the Person class for handling personal information and calculations
from person import Person

# Import database initialization and session management functions
from database import create_database, SessionLocal

# Import the SQLAlchemy model used to store person records
from models import PersonModel


# Add a new person to the database
def add_person(session):

    # Get the person's first and last name
    name = input("Enter your first name: ")
    last_name = input("Enter your last name: ")

    try:
        # Get and convert the user's input into appropriate data types
        birth_year = int(input("Enter your birth year: "))
        height = float(input("Enter your height in cm: "))
        weight = float(input("Enter your weight in kg: "))

        # Create an object from the Person class
        person = Person(
            name,
            last_name,
            birth_year,
            height,
            weight
        )

        # Calculate the person's Body Mass Index (BMI)
        bmi = person.calculate_bmi()

        # Create a new database record using the PersonModel class
        new_person = PersonModel(
            name=person.name,
            last_name=person.last_name,
            birth_year=person.birth_year,
            height=person.height,
            weight=person.weight,
            bmi=bmi
        )

        # Add the new record to the current database session
        session.add(new_person)

        # Commit the transaction to permanently save the data
        session.commit()

        # Display a success message and the person's information
        print("\nPerson successfully saved!")
        person.display_info()

    except ValueError as error:
        # Handle invalid input or validation errors
        print("Invalid information:", error)

        # Roll back the current transaction if an error occurs
        session.rollback()


# Retrieve and display all people stored in the database
def show_people(session):

    # Fetch all records from the persons table
    people = session.query(PersonModel).all()

    # Check whether the database contains any records
    if not people:
        print("No people found!")
        return

    # Iterate through all retrieved records
    for person in people:

        print("----------------------")

        # Display the person's database ID
        print(f"ID: {person.id}")

        # Display the person's full name
        print(f"Name: {person.name} {person.last_name}")

        # Display the person's birth year
        print(f"Birth year: {person.birth_year}")

        # Display the person's height and weight
        print(f"Height: {person.height}")
        print(f"Weight: {person.weight}")

        # Display the calculated BMI
        print(f"BMI: {person.bmi}")


# Main function that controls the application workflow
def main():

    # Create the database and its tables if they do not exist
    create_database()

    # Open a database session and automatically close it when finished
    with SessionLocal() as session:

        # Keep the application running until the user chooses to exit
        while True:

            # Display the main menu
            print("\n1. Add person")
            print("2. Show people")
            print("3. Exit")

            # Get the user's menu selection
            choice = input("Enter your choice: ")

            # Call the function to add a new person
            if choice == "1":
                add_person(session)

            # Call the function to display all saved people
            elif choice == "2":
                show_people(session)

            # Exit the application
            elif choice == "3":
                print("Goodbye!")
                break

            # Handle invalid menu selections
            else:
                print("Invalid choice!")


# Check whether this file is being executed directly
if __name__ == "__main__":

    # Start the application
    main()