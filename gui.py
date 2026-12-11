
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

        # Store the main application window
        self.root = root

        # Set the window title and dimensions
        self.root.title("BMI Management System")
        self.root.geometry("1100x750")

        # Create the database and its tables if they do not exist
        create_database()

        # Initialize StringVar objects to manage user input fields
        self.name_var = tk.StringVar()
        self.last_name_var = tk.StringVar()
        self.birth_year_var = tk.StringVar()
        self.height_var = tk.StringVar()
        self.weight_var = tk.StringVar()

        # Build the graphical interface
        self.create_widgets()

        # Load existing person records into the table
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

            # Create a label for each input field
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

        # Calculate the person's age and BMI
        ttk.Button(
            button_frame,
            text="Calculate",
            command=self.calculate
        ).grid(row=0, column=0, padx=5)

        # Save a new person record to the database
        ttk.Button(
            button_frame,
            text="Save",
            command=self.save_person
        ).grid(row=0, column=1, padx=5)

        # Display all registered people in the table
        ttk.Button(
            button_frame,
            text="Show People",
            command=self.show_people
        ).grid(row=0, column=2, padx=5)

        # Display statistical information about registered people
        ttk.Button(
            button_frame,
            text="Statistics",
            command=self.show_statistics
        ).grid(row=0, column=3, padx=5)

        # Delete the selected person from the database
        ttk.Button(
            button_frame,
            text="Remove",
            command=self.remove_person
        ).grid(row=0, column=4, padx=5)

        # Create a label to display calculation results
        self.result_label = ttk.Label(
            self.root,
            text="Age: -       BMI: -",
            font=("Arial", 12, "bold")
        )
        self.result_label.pack(pady=10)

        # Create a frame to display registered people in a table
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

            # Set the column heading text
            self.tree.heading(
                column,
                text=column
            )

            # Set the column width and center alignment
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

        # Display the table on the left side of the frame
        self.tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Display the scrollbar on the right side of the frame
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

        # Convert input strings into their appropriate data types
        birth_year = int(self.birth_year_var.get())
        height = float(self.height_var.get())
        weight = float(self.weight_var.get())

        # Create a Person object to validate and manage the data
        person = Person(
            name,
            last_name,
            birth_year,
            height,
            weight
        )

        # Return the validated Person object
        return person

    # ---------------- CALCULATE ----------------

    # Calculate and display the person's age and BMI
    def calculate(self):

        try:

            # Retrieve and validate the person's information
            person = self.get_person()

            # Calculate age and BMI using the Person class methods
            age = person.calculate_age()
            bmi = person.calculate_bmi()

            # Update the result label with the calculated values
            self.result_label.config(
                text=f"Age: {age}       BMI: {bmi}"
            )

        # Handle invalid input and data type errors
        except (ValueError, TypeError) as error:

            # Display an error message to the user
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

            # Open a database session for saving the record
            with SessionLocal() as session:

                # Create a new database model instance
                new_person = PersonModel(
                    name=person.name,
                    last_name=person.last_name,
                    birth_year=person.birth_year,
                    height=person.height,
                    weight=person.weight,
                    bmi=bmi
                )

                # Add the new record to the current session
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

            # Clear the input fields after successful saving
            self.clear_fields()

            # Refresh the table to display the new record
            self.show_people()

        # Handle invalid input and conversion errors
        except (ValueError, TypeError) as error:

            # Display an error message
            messagebox.showerror(
                "Invalid Input",
                str(error)
            )

    # ---------------- SHOW PEOPLE ----------------

    # Retrieve and display all registered people from the database
    def show_people(self):

        # Remove all existing rows from the table
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Open a database session to retrieve person records
        with SessionLocal() as session:

            # Fetch all records from the persons table
            people = session.query(PersonModel).all()

            # Iterate through the retrieved database records
            for person in people:

                # Calculate the person's current age
                age = date.today().year - person.birth_year

                # Insert the person's information into the Treeview table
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

        # Get the currently selected row from the table
        selected_item = self.tree.selection()

        # Check whether a row has been selected
        if not selected_item:

            # Display a warning if no person is selected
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

        # Cancel the operation if the user selects No
        if not confirm:
            return

        # Open a database session to perform the deletion
        with SessionLocal() as session:

            # Retrieve the person using their primary key
            person = session.get(
                PersonModel,
                person_id
            )

            # Check whether the person exists in the database
            if person:

                # Mark the selected record for deletion
                session.delete(person)

                # Commit the transaction to permanently delete the record
                session.commit()

            else:

                # Display a warning if the record does not exist
                messagebox.showwarning(
                    "Warning",
                    "Person not found!"
                )

                return

        # Display a success message after deletion
        messagebox.showinfo(
            "Success",
            "Person deleted successfully!"
        )

        # Refresh the table after deleting the record
        self.show_people()

    # ---------------- STATISTICS ----------------

    # Calculate and display statistical information about registered people
    def show_statistics(self):

        # Open a database session to retrieve all person records
        with SessionLocal() as session:

            # Fetch all registered people
            people = session.query(PersonModel).all()

            # Check whether there are any registered people
            if not people:

                # Display an informational message if the database is empty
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

            # Calculate the average height and weight
            avg_height = sum(heights) / len(heights)
            avg_weight = sum(weights) / len(weights)

            # Find the maximum and minimum height values
            max_height = max(heights)
            min_height = min(heights)

            # Find the maximum and minimum weight values
            max_weight = max(weights)
            min_weight = min(weights)

            # Format all statistical results into a single text string
            statistics_text = f"""
Number of People: {len(people)}

HEIGHT STATISTICS

Average Height: {avg_height:.2f} cm
Maximum Height: {max_height:.2f} cm
Minimum Height: {min_height:.2f} cm

WEIGHT STATISTICS

Average Weight: {avg_weight:.2f} kg
Maximum Weight: {max_weight:.2f} kg
Minimum Weight: {min_weight:.2f} kg
"""

            # Display the statistical results in a message box
            messagebox.showinfo(
                "Statistics",
                statistics_text
            )

    # ---------------- CLEAR INPUTS ----------------

    # Clear all input fields after saving a person
    def clear_fields(self):

        # Reset each StringVar to an empty string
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

    # Start the Tkinter event loop and keep the window running
    root.mainloop()
