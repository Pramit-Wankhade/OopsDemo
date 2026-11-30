class Course_info:
    college_name="Saraswati"

    def __init__(self,course_name,duration):
        self.course_name=course_name
        self.duration=duration

    def showinfo(self):
        print(f"My course is {self.course_name} of duration {self.duration} years at {self.college_name}")

c1=Course_info("Information Technology",4)
c2=Course_info("Computer Science",4)
c1.showinfo()
c2.showinfo()