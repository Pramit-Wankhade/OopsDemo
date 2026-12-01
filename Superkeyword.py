class company:
    def getCompanyName(self):
        print("In parent class company")
        return "Google"

class employee(company):
    def info(self):
        c_name=super().getCompanyName()
        print("Pramit Works at",c_name)

emp=employee()
emp.info()