# Student-Management-System
# 🎓 Student Management System


A clean, console-based **Student Management System** built in Python — designed to demonstrate solid Object-Oriented Programming principles (encapsulation, abstraction, and inheritance) while solving a real, practical problem: keeping track of students, their marks, and their academic standing, all backed by persistent CSV storage.


---

## ✨ Features

- ➕ **Add** new student records
- 📋 **Display** all students in a clean tabular view
- 🔍 **Search** for a student instantly by ID
- ✏️ **Update** a student's name and/or marks
- 🗑️ **Delete** a student record
- 📊 **Calculate** the class average marks
- 💾 **Persistent storage** via CSV — your data survives after you close the program
- 🛡️ **Encapsulated data model** — student details are protected using private attributes and accessed only through getters/setters

---

## 🏗️ Design & Architecture

This project isn't just "functions in a loop" — it's built around core OOP principles:

| Principle | Where it shows up |
|---|---|
| **Abstraction** | `RecordSystem` is an abstract base class (`ABC`) defining the contract every record system must follow: `add_record`, `display_records`, `save_records` |
| **Inheritance** | `StudentManagementSystem` inherits from `RecordSystem` and implements its abstract methods |
| **Encapsulation** | The `Student` class hides its data (`__student_id`, `__name`, `__marks`) behind private attributes, exposed only via getters and setters |
| **Separation of Concerns** | `Student` handles *data*, `StudentManagementSystem` handles *logic and storage*, `main()` handles the *user interface* |

```
RecordSystem (Abstract Base Class)
        │
        ▼
StudentManagementSystem  ────uses────►  Student
   (logic + storage)                 (data + encapsulation)
```

