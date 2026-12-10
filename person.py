from datetime import date


class Person:

    def __init__(self , name , last_name , birth_year , height , weight ):
        
        if not isinstance(name , str) or not name.strip():
            raise ValueError("name should be a string and not empty")
        
        if float(height) <= 0:
            raise ValueError ("height must be positive")

        if float(weight) <= 0:
           raise ValueError ("weigh must be positive")

        if not isinstance(birth_year , int):
            raise ValueError("birth year must be positive")

        current_year = date.today().year
        if birth_year <= 0 or birth_year > current_year:
            raise ValueError("please enter a valid")

        self.name = name
        self.last_name = last_name
        self.birth_year = birth_year
        self.height = height
        self.weight = weight

    def calculate_age(self):
        current_year = date.today().year
        return current_year - self.birth_year

    def calculate_bmi(self):
            height_by_meter = self.height / 100
            return round(self.weight / (height_by_meter ** 2),2)

    def display_info(self):
        print(f"name: {self.name} {self.last_name}")
        print("weight : " , self.weight)
        print("height : " , self.height)
        print("age : " , self.calculate_age())
        print("BMI: " , self.calculate_bmi())