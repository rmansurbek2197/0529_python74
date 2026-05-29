class GPAAnalyzer:
    def __init__(self):
        self.courses = []

    def add_course(self, name, grade, credits):
        self.courses.append({"name": name, "grade": grade, "credits": credits})

    def calculate_gpa(self):
        total_credits = 0
        total_grade_points = 0
        for course in self.courses:
            total_credits += course["credits"]
            total_grade_points += course["grade"] * course["credits"]
        return total_grade_points / total_credits if total_credits > 0 else 0

    def get_report(self):
        report = []
        for course in self.courses:
            report.append(f"Kurs: {course['name']}, Baholash: {course['grade']}, Kredit: {course['credits']}")
        return "\n".join(report)

    def get_average_grade(self):
        total_grade = 0
        for course in self.courses:
            total_grade += course["grade"]
        return total_grade / len(self.courses) if self.courses else 0


def main():
    analyzer = GPAAnalyzer()
    while True:
        print("1. Kurs qo'shish")
        print("2. GPA hisoblash")
        print("3. Hisobot olish")
        print("4. O'rtacha ball hisoblash")
        print("5. Chiqish")
        choice = input("Tanlang: ")
        if choice == "1":
            name = input("Kurs nomi: ")
            grade = float(input("Baholash: "))
            credits = int(input("Kredit: "))
            analyzer.add_course(name, grade, credits)
        elif choice == "2":
            print(f"GPA: {analyzer.calculate_gpa():.2f}")
        elif choice == "3":
            print(analyzer.get_report())
        elif choice == "4":
            print(f"O'rtacha ball: {analyzer.get_average_grade():.2f}")
        elif choice == "5":
            break
        else:
            print("Tanlov noto'g'ri")

if __name__ == "__main__":
    main()