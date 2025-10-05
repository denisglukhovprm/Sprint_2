class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name, hourse=None, rest_days=0, email=None):
        self.name = name
        self.hours = hourse
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, name, hours=None, rest_days=0, email=None):
        if hours is None:
            calculated_hours = (7 - rest_days) * 8
        else:
            calculated_hours = hours
        return cls(name, calculated_hours, rest_days, email)
    
    @classmethod
    def get_email(cls, name, hours=None, rest_days=0, email=None):
        if email is None:
            email = f"{name}@email.com"
        return cls(name, hours, rest_days, email)
    
    @classmethod
    def set_hourly_payment(cls, new_payment):
        cls.hourly_payment = new_payment

    def salary(self):
        hours = self.hours if self.hours is not None else 0
        return hours * self.hourly_payment
    
employee1 = EmployeeSalary.get_hours("Иван", rest_days = 2)
print(employee1.hours)
employee2 = EmployeeSalary.get_email("anna")
print(employee2.email)
EmployeeSalary.set_hourly_payment(500)
print(employee1.salary())