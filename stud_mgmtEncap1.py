class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Marks:", self.marks)


class StudentManagementSystem:
    def __init__(self):
        self.studentlist = []

    def add_student(self, name, roll_no, marks):
        student = Student(name, roll_no, marks)
        self.studentlist.append(student)
        return True

    def display_students(self):
        for student in self.studentlist:
            student.display()

    def find_student(self, roll_no):
        print("Student_Roll_no:", roll_no)
        for student in self.studentlist:
            print("Student_Roll_no:", student.roll_no)
            if student.roll_no == roll_no:
                student.display()


def main():
    system = StudentManagementSystem()
    system.add_student("Pramit", 65, 85)
    system.add_student("Amit", 23, 67)
    # system.display_students()
    system.find_student(65)


if __name__ == "__main__":
    main()
