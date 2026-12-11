from datetime import date


class Person:
    # Initialize a Person object with personal information
    def __init__(self, name, last_name, birth_year, height, weight):

        # Validate that the name is a non-empty string
        if not isinstance(name, str) or not name.strip():
            raise ValueError("name should be a string and not empty")

        # Validate that height is a positive number
        if float(height) <= 0:
            raise ValueError("height must be positive")

        # Validate that weight is a positive number
        if float(weight) <= 0:
            raise ValueError("weight must be positive")

        # Check that birth year is an integer
        if not isinstance(birth_year, int):
            raise ValueError("birth year must be an integer")

        # Get the current year
        current_year = date.today().year

        # Validate the birth year
        if birth_year <= 0 or birth_year > current_year:
            raise ValueError("please enter a valid birth year")

        # Store personal information as object attributes
        self.name = name
        self.last_name = last_name
        self.birth_year = birth_year
        self.height = height
        self.weight = weight

    # Calculate the person's age based on the current year
    def calculate_age(self):
        current_year = date.today().year
        return current_year - self.birth_year

    # Calculate Body Mass Index (BMI)
    def calculate_bmi(self):
        # Convert height from centimeters to meters
        height_by_meter = self.height / 100

        # Calculate BMI and round the result to two decimal places
        return round(self.weight / (height_by_meter ** 2), 2)

    # Display all personal information, age, and BMI
    def display_info(self):
        print(f"name: {self.name} {self.last_name}")
        print("weight : ", self.weight)
        print("height : ", self.height)
        print("age : ", self.calculate_age())
        print("BMI: ", self.calculate_bmi())