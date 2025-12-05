class Courses:
    def __init__(self):
        self.courses = {}  # code → (title, credit)

    def add_course(self):
        code = input("Enter Course Code: ")

        if code in self.courses:
            print("❌ Course code already exists! Use another code.")
            return

        title = input("Enter Course Title: ")
        credit = int(input("Enter Credit Hours: "))

        self.courses[code] = (title, credit)
        print("✔ Course added successfully!")

    def list_courses(self):
        if not self.courses:
            print("No courses added.")
            return

        print("\nCourses:")
        for code, (title, credit) in self.courses.items():
            print(f"{code} - {title} | Credit: {credit}")

    def get_courses(self):
        return self.courses
