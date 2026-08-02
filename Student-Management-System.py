import csv
from abc import ABC, abstractmethod

# Abstract Base Class
class RecordSystem(ABC):
    @abstractmethod
    def add_record(self, *args, **kwargs):
        pass

    @abstractmethod
    def display_records(self):
        pass

    @abstractmethod
    def save_records(self):
        pass


# Student Class
class Student:
    def __init__(self, student_id, name, marks):
        self.__student_id = student_id  # encapsulation
        self.__name = name
        self.__marks = marks

    # Getters
    def get_id(self):
        return self.__student_id

    def get_name(self):
        return self.__name

    def get_marks(self):
        return self.__marks

    # Setters
    def set_name(self, name):
        self.__name = name

    def set_marks(self, marks):
        self.__marks = marks


# Derived Class
class StudentManagementSystem(RecordSystem):
    def __init__(self, filename="students.csv"):
        self.students = []
        self.filename = filename
        self.load_records()

    def add_record(self, student_id, name, marks):
        try:
            student = Student(student_id, name, marks)
            self.students.append(student)
            print("Student added successfully.")
        except Exception as e:
            print("Error adding student:", e)

    def display_records(self):
        if not self.students:
            print("No student records found.")
        else:
            for s in self.students:
                print(f"ID: {s.get_id()}, Name: {s.get_name()}, Marks: {s.get_marks()}")

    def search_student(self, student_id):
        for s in self.students:
            if s.get_id() == student_id:
                return s
        return None

    def update_student(self, student_id, name=None, marks=None):
        student = self.search_student(student_id)
        if student:
            if name:
                student.set_name(name)
            if marks is not None:
                student.set_marks(marks)
            print("Student updated successfully.")
        else:
            print("Student not found.")

    def delete_student(self, student_id):
        student = self.search_student(student_id)
        if student:
            self.students.remove(student)
            print("Student deleted successfully.")
        else:
            print("Student not found.")

    def calculate_average(self):
        if not self.students:
            print("No students to calculate average.")
            return
        avg = sum(s.get_marks() for s in self.students) / len(self.students)
        print(f"Average Marks: {avg:.2f}")

    def save_records(self):
        try:
            with open(self.filename, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["ID", "Name", "Marks"])
                for s in self.students:
                    writer.writerow([s.get_id(), s.get_name(), s.get_marks()])
            print("Records saved successfully.")
        except Exception as e:
            print("Error saving records:", e)

    def load_records(self):
        try:
            with open(self.filename, "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    self.students.append(Student(row["ID"], row["Name"], int(row["Marks"])))
        except FileNotFoundError:
            # No file yet, ignore
            pass
        except Exception as e:
            print("Error loading records:", e)


# Console Menu
def main():
    sms = StudentManagementSystem()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Calculate Average Marks")
        print("7. Save Records")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            sid = input("Enter ID: ")
            name = input("Enter Name: ")
            try:
                marks = int(input("Enter Marks: "))
                sms.add_record(sid, name, marks)
            except ValueError:
                print("Invalid marks. Must be an integer.")
        elif choice == "2":
            sms.display_records()
        elif choice == "3":
            sid = input("Enter ID to search: ")
            student = sms.search_student(sid)
            if student:
                print(f"Found -> ID: {student.get_id()}, Name: {student.get_name()}, Marks: {student.get_marks()}")
            else:
                print("Student not found.")
        elif choice == "4":
            sid = input("Enter ID to update: ")
            name = input("Enter new name (leave blank to skip): ")
            marks_input = input("Enter new marks (leave blank to skip): ")
            marks = int(marks_input) if marks_input else None
            sms.update_student(sid, name if name else None, marks)
        elif choice == "5":
            sid = input("Enter ID to delete: ")
            sms.delete_student(sid)
        elif choice == "6":
            sms.calculate_average()
        elif choice == "7":
            sms.save_records()
        elif choice == "8":
            sms.save_records()
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
