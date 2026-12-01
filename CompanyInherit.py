class person:
    def person_info(self,name,age):
        print("Inside person class")
        print("Name:",name,"Age:",age)

class company:
    def company_info(self,company_name,location):
        print("Inside company class")
        print("Company Name:",company_name,"Location:",location)

class employee(person,company):
    def employee_info(self,salary,skill):
        print("Inside employee class")
        print("Salary:",salary,"Skill:",skill)

emp=employee()
emp.person_info("Pramit",22)
emp.company_info("Google","Mumbai")
emp.employee_info(70000,"Python")
    