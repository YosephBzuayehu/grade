class Results:
    def __init__(self):
        self.results = []    # stores (student_id, course_code, letter_grade, grade_point)

    # ---------------------- GRADE CONVERSION -------------------------
    def score_to_letter(self, score):
        if score > 90: return "A+"
        elif score >= 85: return "A"
        elif score >= 80: return "A-"
        elif score >= 75: return "B+"
        elif score >= 70: return "B"
        elif score >= 65: return "B-"
        elif score >= 60: return "C+"
        elif score >= 55: return "C"
        elif score >= 50: return "C-"
        elif score >= 45: return "D+"
        elif score >= 40: return "D"
        else: return "F"

    def grade_point(self, letter):
        table = {
            "A+": 4.0, "A": 4.0, "A-": 3.75,
            "B+": 3.5, "B": 3.0, "B-": 2.75,
            "C+": 2.5, "C": 2.0, "C-": 1.75,
            "D+": 1.5, "D": 1.0, "F": 0
        }
        return table[letter]

    # ---------------------- ADD RESULT -------------------------
    def add_result(self, students, courses):
        sid = input("Enter Student ID: ")

        # Check student exists
        if sid not in students.get_students():
            print("❌ Student not found. Register first!")
            return

        code = input("Enter Course Code: ")

        # Check course exists
        if code not in courses.get_courses():
            print("❌ Course not found!")
            return

        # Prevent duplicate result for same student+course
        for st_id, crs, _, _ in self.results:
            if st_id == sid and crs == code:
                print("❌ This student already has a result for this course!")
                return

        score = float(input("Enter Score (0–100): "))
        letter = self.score_to_letter(score)
        gpoint = self.grade_point(letter)

        self.results.append((sid, code, letter, gpoint))
        print(f"✔ Result added: Letter = {letter}, Point = {gpoint}")

    # ---------------------- LIST RESULT -------------------------
    def list_results(self, students):
        sid = input("Enter Student ID to view results: ")

        # Check if student is registered
        if sid not in students.get_students():
            print("❌ Student ID not registered. Please register first.")
            return

        print(f"\nResults for Student: {sid}")
        found = False

        for st_id, code, letter, gp in self.results:
            if st_id == sid:
                print(f"{sid} - {code} → {letter} ({gp})")
                found = True

        if not found:
            print("⚠ No results found for this student.")

    # ---------------------- GET ALL RESULTS -------------------------
    def get_results(self):
        return self.results
