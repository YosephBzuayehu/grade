class GradeReport:
    def __init__(self, students, courses, results):
        self.students = students.get_students()
        self.courses = courses.get_courses()
        self.results = results.get_results()

    def calculate_gpa(self):
        sid = input("Enter Student ID for GPA: ")

        if sid not in self.students:
            print("Student not found.")
            return

        info = self.students[sid]
        print(f"\nGrade Report for {info['fname']} {info['lname']} ({info['dept']})\n")

        total_points = 0
        total_credits = 0

        for st_id, course_code, letter, gp in self.results:
            if st_id == sid:
                title, credit = self.courses[course_code]
                print(f"{course_code} - {title} | Credit: {credit} | Grade: {letter} ({gp})")

                total_points += gp * credit
                total_credits += credit

        if total_credits == 0:
            print("No courses found for this student.")
            return

        gpa = total_points / total_credits
        print(f"\nTotal Credits: {total_credits}")
        print(f"Total Grade Points: {total_points}")
        print(f"GPA: {gpa:.2f}\n")
