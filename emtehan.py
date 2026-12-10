
from person import Person
from database import create_database, SessionLocal
from models import PersonModel


def add_person(session):

    name = input("Enter your first name: ")
    last_name = input("Enter your last name: ")

    try:
        birth_year = int(input("Enter your birth year: "))
        height = float(input("Enter your height in cm: "))
        weight = float(input("Enter your weight in kg: "))

        # ساخت شیء از کلاس Person
        person = Person(
            name,
            last_name,
            birth_year,
            height,
            weight
        )

        # محاسبه BMI
        bmi = person.calculate_bmi()

        # ساخت رکورد دیتابیس
        new_person = PersonModel(
            name=person.name,
            last_name=person.last_name,
            birth_year=person.birth_year,
            height=person.height,
            weight=person.weight,
            bmi=bmi
        )

        # ذخیره در دیتابیس
        session.add(new_person)
        session.commit()

        print("\nPerson successfully saved!")
        person.display_info()

    except ValueError as error:
        print("Invalid information:", error)

        session.rollback()


def show_people(session):

    people = session.query(PersonModel).all()

    if not people:
        print("No people found!")
        return

    for person in people:

        print("----------------------")
        print(f"ID: {person.id}")
        print(f"Name: {person.name} {person.last_name}")
        print(f"Birth year: {person.birth_year}")
        print(f"Height: {person.height}")
        print(f"Weight: {person.weight}")
        print(f"BMI: {person.bmi}")


def main():

    create_database()

    with SessionLocal() as session:

        while True:

            print("\n1. Add person")
            print("2. Show people")
            print("3. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                add_person(session)

            elif choice == "2":
                show_people(session)

            elif choice == "3":
                print("Goodbye!")
                break

            else:
                print("Invalid choice!")


if __name__ == "__main__":
    main()

