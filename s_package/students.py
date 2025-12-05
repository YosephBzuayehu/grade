class Students:
    def __init__(self):
        self.students = {}   # id → data

    def register_student(self):
        sid = input("Enter Student ID: ")

        if sid in self.students:
            print("❌ Student ID already exists!")
            return

        fname = input("Enter Student First Name: ")
        lname = input("Enter Student Last Name: ")
        dept = input("Enter Department: ")

        self.students[sid] = {
            "fname": fname,
            "lname": lname,
            "dept": dept
        }

        print("✔ Student registered successfully!")

    def list_students(self):
        if not self.students:
            print("No students registered.")
            return

        print("\nRegistered Students:")
        for sid, info in self.students.items():
            print(f"{sid} - {info['fname']} {info['lname']} ({info['dept']})")

    def get_students(self):
        return self.students
