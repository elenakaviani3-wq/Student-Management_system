
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

from person import Person
from database import create_database, SessionLocal
from models import PersonModel


class PersonGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("BMI Management System")
        self.root.geometry("1100x750")

        # Create database
        create_database()

        # Input variables
        self.name_var = tk.StringVar()
        self.last_name_var = tk.StringVar()
        self.birth_year_var = tk.StringVar()
        self.height_var = tk.StringVar()
        self.weight_var = tk.StringVar()

        self.create_widgets()
        self.show_people()

    # ---------------- CREATE WIDGETS ----------------

    def create_widgets(self):

        title = tk.Label(
            self.root,
            text="BMI Management System",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=15)

        # Input section

        input_frame = ttk.LabelFrame(
            self.root,
            text="Person Information",
            padding=15
        )
        input_frame.pack(fill="x", padx=20, pady=10)

        fields = [
            ("First Name", self.name_var),
            ("Last Name", self.last_name_var),
            ("Birth Year", self.birth_year_var),
            ("Height (cm)", self.height_var),
            ("Weight (kg)", self.weight_var)
        ]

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

        # Buttons section

        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=10)

        ttk.Button(
            button_frame,
            text="Calculate",
            command=self.calculate
        ).grid(row=0, column=0, padx=5)

        ttk.Button(
            button_frame,
            text="Save",
            command=self.save_person
        ).grid(row=0, column=1, padx=5)

        ttk.Button(
            button_frame,
            text="Show People",
            command=self.show_people
        ).grid(row=0, column=2, padx=5)

        ttk.Button(
            button_frame,
            text="Statistics",
            command=self.show_statistics
        ).grid(row=0, column=3, padx=5)

        ttk.Button(
            button_frame,
            text="Remove",
            command=self.remove_person
        ).grid(row=0, column=4, padx=5)

        # Result section

        self.result_label = ttk.Label(
            self.root,
            text="Age: -       BMI: -",
            font=("Arial", 12, "bold")
        )
        self.result_label.pack(pady=10)

        # Table section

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

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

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

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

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

    def get_person(self):

        name = self.name_var.get().strip()
        last_name = self.last_name_var.get().strip()

        if not name or not last_name:
            raise ValueError(
                "Please enter first name and last name."
            )

        birth_year = int(self.birth_year_var.get())
        height = float(self.height_var.get())
        weight = float(self.weight_var.get())

        person = Person(
            name,
            last_name,
            birth_year,
            height,
            weight
        )

        return person

    # ---------------- CALCULATE ----------------

    def calculate(self):

        try:

            person = self.get_person()

            age = person.calculate_age()
            bmi = person.calculate_bmi()

            self.result_label.config(
                text=f"Age: {age}       BMI: {bmi}"
            )

        except (ValueError, TypeError) as error:

            messagebox.showerror(
                "Invalid Input",
                str(error)
            )

    # ---------------- SAVE PERSON ----------------

    def save_person(self):

        try:

            person = self.get_person()

            bmi = person.calculate_bmi()

            with SessionLocal() as session:

                new_person = PersonModel(
                    name=person.name,
                    last_name=person.last_name,
                    birth_year=person.birth_year,
                    height=person.height,
                    weight=person.weight,
                    bmi=bmi
                )

                session.add(new_person)
                session.commit()

            messagebox.showinfo(
                "Success",
                "Person successfully saved!"
            )

            self.result_label.config(
                text=f"Age: {person.calculate_age()}       BMI: {bmi}"
            )

            self.clear_fields()
            self.show_people()

        except (ValueError, TypeError) as error:

            messagebox.showerror(
                "Invalid Input",
                str(error)
            )

    # ---------------- SHOW PEOPLE ----------------

    def show_people(self):

        # Clear previous table data

        for item in self.tree.get_children():
            self.tree.delete(item)

        with SessionLocal() as session:

            people = session.query(PersonModel).all()

            for person in people:

                age = date.today().year - person.birth_year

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

    def remove_person(self):

        selected_item = self.tree.selection()

        if not selected_item:

            messagebox.showwarning(
                "Warning",
                "Please select a person first!"
            )

            return

        person_id = self.tree.item(
            selected_item[0]
        )["values"][0]

        confirm = messagebox.askyesno(
            "Confirm",
            "Are you sure you want to delete this person?"
        )

        if not confirm:
            return

        with SessionLocal() as session:

            person = session.get(
                PersonModel,
                person_id
            )

            if person:

                session.delete(person)
                session.commit()

            else:

                messagebox.showwarning(
                    "Warning",
                    "Person not found!"
                )

                return

        messagebox.showinfo(
            "Success",
            "Person deleted successfully!"
        )

        self.show_people()

    # ---------------- STATISTICS ----------------

    def show_statistics(self):

        with SessionLocal() as session:

            people = session.query(PersonModel).all()

            if not people:

                messagebox.showinfo(
                    "Statistics",
                    "No people registered yet."
                )

                return

            heights = [
                person.height for person in people
            ]

            weights = [
                person.weight for person in people
            ]

            avg_height = sum(heights) / len(heights)
            avg_weight = sum(weights) / len(weights)

            max_height = max(heights)
            min_height = min(heights)

            max_weight = max(weights)
            min_weight = min(weights)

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

            messagebox.showinfo(
                "Statistics",
                statistics_text
            )

    # ---------------- CLEAR INPUTS ----------------

    def clear_fields(self):

        self.name_var.set("")
        self.last_name_var.set("")
        self.birth_year_var.set("")
        self.height_var.set("")
        self.weight_var.set("")


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":

    root = tk.Tk()

    app = PersonGUI(root)

    root.mainloop()
