
from model import model

def add_employee(data):
    if model.get_employee(data.empid):
        return {"message": "Employee ID Already Exists"}

    model.add_employee(data.model_dump())
    return {"message": "Employee Added Successfully"}

def get_employees():
    return model.get_employees()

def get_employee(empid):
    return model.get_employee(empid)

def update_employee(empid, data):
    result = model.update_employee(
        empid, data.model_dump(exclude_unset=True)
    )
    if result:
        return result
    return {"message": "Employee Not Found"}

def delete_employee(empid):
    if model.delete_employee(empid):
        return {"message": "Employee Deleted Successfully"}
    return {"message": "Employee Not Found"}

def get_high_salary():
    return model.get_high_salary()

def get_highest_salary():
    return model.get_highest_salary()
