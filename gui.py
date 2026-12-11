
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

# Import the Person class for data validation and calculations
from person import Person

# Import database initialization and session management
from database import create_database, SessionLocal

# Import the SQLAlchemy model for database operations
from models import PersonModel


# Define the main GUI class for the BMI Management System
class PersonGUI:

    # Initialize the application window and its components
    def __init__(self, root):

        self.root = root
        self.root.title("BMI Management System")
        self.root.geometry("1100x750")

        # Create the database and its tables if they do not exist
        create_database()

        # Initialize variables for user input fields
        self.name_var = tk.StringVar()
        self.last_name_var = tk.StringVar()
        self.birth_year_var = tk.StringVar()
        self.height_var = tk.StringVar()
        self.weight_var = tk.StringVar()

        # Build the graphical interface
        self.create_widgets()

        # Automatically load existing records into the table
        self.show_people()

    # ---------------- CREATE WIDGETS ----------------

    # Create and arrange all GUI components
    def create_widgets(self):

        # Create the main application title
        title = tk.Label(
            self.root,
            text="BMI Management System",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=15)

        # Create a frame for collecting personal information
        input_frame = ttk.LabelFrame(
            self.root,
            text="Person Information",
            padding=15
        )
        input_frame.pack(fill="x", padx=20, pady=10)

        # Define input field labels and their corresponding variables
        fields = [
            ("First Name", self.name_var),
            ("Last Name", self.last_name_var),
            ("Birth Year", self.birth_year_var),
            ("Height (cm)", self.height_var),
            ("Weight (kg)", self.weight_var)
        ]

        # Create labels and entry fields dynamically
        for i, (label_text, variable) in enumerate(fields):

            ttk.Label(
                input_frame,
                text=label_text
            ).grid(
                row=i,
                column=0,
                padx=10,
                pady=7,
                sticky="w"
            )

            # Create an entry widget connected to its StringVar
            ttk.Entry(
                input_frame,
                textvariable=variable,
                width=30
            ).grid(
                row=i,
                column=1,
                padx=10,
                pady=7
            )

        # Create a frame to organize application buttons
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=10)

        # Calculate button
        ttk.Button(
            button_frame,
            text="Calculate",
            command=self.calculate
        ).grid(row=0, column=0, padx=5)

        # Save button
        ttk.Button(
            button_frame,
            text="Save",
            command=self.save_person
        ).grid(row=0, column=1, padx=5)

        # Show People button removed because records
        # are already displayed automatically in the main table.

        # Statistics button
        ttk.Button(
            button_frame,
            text="Statistics",
            command=self.show_statistics
        ).grid(row=0, column=2, padx=5)

        # Remove button
        ttk.Button(
            button_frame,
            text="Remove",
            command=self.remove_person
        ).grid(row=0, column=3, padx=5)

        # Create a label to display calculation results
        self.result_label = ttk.Label(
            self.root,
            text="Age: -       BMI: -",
            font=("Arial", 12, "bold")
        )
        self.result_label.pack(pady=10)

        # Create a frame to display registered people
        table_frame = ttk.LabelFrame(
            self.root,
            text="Registered People",
            padding=10
        )
        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        # Define the columns of the Treeview table
        columns = (
            "ID",
            "Name",
            "Last Name",
            "Birth Year",
            "Age",
            "Height",
            "Weight",
            "BMI"
        )

        # Create a Treeview widget to display database records
        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        # Configure the headings and alignment of each column
        for column in columns:

            self.tree.heading(
                column,
                text=column
            )

            self.tree.column(
                column,
                width=110,
                anchor="center"
            )

        # Create a vertical scrollbar for the table
        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        # Connect the scrollbar to the Treeview widget
        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

    # ---------------- GET PERSON DATA ----------------

    # Retrieve user input, validate it, and create a Person object
    def get_person(self):

        # Get the entered names and remove unnecessary whitespace
        name = self.name_var.get().strip()
        last_name = self.last_name_var.get().strip()

        # Ensure that both first name and last name are provided
        if not name or not last_name:
            raise ValueError(
                "Please enter first name and last name."
            )

        # Convert input strings into appropriate data types
        birth_year = int(self.birth_year_var.get())
        height = float(self.height_var.get())
        weight = float(self.weight_var.get())

        # Create a Person object to validate the information
        person = Person(
            name,
            last_name,
            birth_year,
            height,
            weight
        )

        return person

    # ---------------- CALCULATE ----------------

    # Calculate and display the person's age and BMI
    def calculate(self):

        try:

            # Retrieve and validate the person's information
            person = self.get_person()

            # Calculate age and BMI
            age = person.calculate_age()
            bmi = person.calculate_bmi()

            # Display the calculated results
            self.result_label.config(
                text=f"Age: {age}       BMI: {bmi}"
            )

        except (ValueError, TypeError) as error:

            # Display an error message for invalid input
            messagebox.showerror(
                "Invalid Input",
                str(error)
            )

    # ---------------- SAVE PERSON ----------------

    # Save a new person's information in the database
    def save_person(self):

        try:

            # Retrieve and validate the user's information
            person = self.get_person()

            # Calculate the person's BMI
            bmi = person.calculate_bmi()

            # Open a database session
            with SessionLocal() as session:

                # Create a new database record
                new_person = PersonModel(
                    name=person.name,
                    last_name=person.last_name,
                    birth_year=person.birth_year,
                    height=person.height,
                    weight=person.weight,
                    bmi=bmi
                )

                # Add the record to the current session
                session.add(new_person)

                # Commit the transaction to save the record
                session.commit()

            # Display a success message
            messagebox.showinfo(
                "Success",
                "Person successfully saved!"
            )

            # Display the calculated age and BMI
            self.result_label.config(
                text=f"Age: {person.calculate_age()}       BMI: {bmi}"
            )

            # Clear the input fields
            self.clear_fields()

            # Refresh the table after saving a new person
            self.show_people()

        except (ValueError, TypeError) as error:

            # Display an error message
            messagebox.showerror(
                "Invalid Input",
                str(error)
            )

    # ---------------- LOAD PEOPLE INTO TABLE ----------------

    # Retrieve and display all registered people
    # This method is used automatically, without a separate button.
    def show_people(self):

        # Remove all existing rows from the table
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Open a database session
        with SessionLocal() as session:

            # Fetch all records from the persons table
            people = session.query(PersonModel).all()

            # Iterate through all retrieved records
            for person in people:

                # Calculate the person's age
                age = date.today().year - person.birth_year

                # Insert the person's information into the table
                self.tree.insert(
                    "",
                    "end",
                    values=(
                        person.id,
                        person.name,
                        person.last_name,
                        person.birth_year,
                        age,
                        person.height,
                        person.weight,
                        person.bmi
                    )
                )

    # ---------------- REMOVE PERSON ----------------

    # Delete the selected person from the database
    def remove_person(self):

        # Get the currently selected row
        selected_item = self.tree.selection()

        # Check whether a row has been selected
        if not selected_item:

            messagebox.showwarning(
                "Warning",
                "Please select a person first!"
            )

            return

        # Retrieve the database ID from the selected row
        person_id = self.tree.item(
            selected_item[0]
        )["values"][0]

        # Ask the user to confirm the deletion
        confirm = messagebox.askyesno(
            "Confirm",
            "Are you sure you want to delete this person?"
        )

        if not confirm:
            return

        # Open a database session
        with SessionLocal() as session:

            # Retrieve the selected person using their primary key
            person = session.get(
                PersonModel,
                person_id
            )

            # Check whether the person exists
            if person:

                # Delete the selected database record
                session.delete(person)

                # Commit the deletion
                session.commit()

            else:

                messagebox.showwarning(
                    "Warning",
                    "Person not found!"
                )

                return

        # Display a success message
        messagebox.showinfo(
            "Success",
            "Person deleted successfully!"
        )

        # Refresh the table after deletion
        self.show_people()

    # ---------------- STATISTICS ----------------

    # Calculate and display statistical information about registered people
    def show_statistics(self):

        # Open a database session
        with SessionLocal() as session:

            # Retrieve all registered people
            people = session.query(PersonModel).all()

            # Check whether the database contains any records
            if not people:

                messagebox.showinfo(
                    "Statistics",
                    "No people registered yet."
                )

                return

            # Extract all height values into a list
            heights = [
                person.height for person in people
            ]

            # Extract all weight values into a list
            weights = [
                person.weight for person in people
            ]

            # Calculate average height and weight
            avg_height = sum(heights) / len(heights)
            avg_weight = sum(weights) / len(weights)

            # Find the person with the maximum height
            tallest_person = max(
                people,
                key=lambda person: person.height
            )

            # Find the person with the minimum height
            shortest_person = min(
                people,
                key=lambda person: person.height
            )

            # Find the person with the maximum weight
            heaviest_person = max(
                people,
                key=lambda person: person.weight
            )

            # Find the person with the minimum weight
            lightest_person = min(
                people,
                key=lambda person: person.weight
            )

            # Format all statistical results into a text string
            statistics_text = f"""
Number of People: {len(people)}

HEIGHT STATISTICS

Average Height: {avg_height:.2f} cm

Tallest Person:
Name: {tallest_person.name} {tallest_person.last_name}
Height: {tallest_person.height:.2f} cm

Shortest Person:
Name: {shortest_person.name} {shortest_person.last_name}
Height: {shortest_person.height:.2f} cm


WEIGHT STATISTICS

Average Weight: {avg_weight:.2f} kg

Heaviest Person:
Name: {heaviest_person.name} {heaviest_person.last_name}
Weight: {heaviest_person.weight:.2f} kg

Lightest Person:
Name: {lightest_person.name} {lightest_person.last_name}
Weight: {lightest_person.weight:.2f} kg
"""

            # Display all statistical results in a message box
            messagebox.showinfo(
                "Statistics",
                statistics_text
            )

    # ---------------- CLEAR INPUTS ----------------

    # Clear all input fields after saving a person
    def clear_fields(self):

        self.name_var.set("")
        self.last_name_var.set("")
        self.birth_year_var.set("")
        self.height_var.set("")
        self.weight_var.set("")


# ---------------- RUN APPLICATION ----------------

# Check whether this file is being executed directly
if __name__ == "__main__":

    # Create the main Tkinter application window
    root = tk.Tk()

    # Create an instance of the PersonGUI class
    app = PersonGUI(root)

    # Start the Tkinter event loop
    root.mainloop()
