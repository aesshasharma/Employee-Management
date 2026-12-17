
employees = []

def add_employee(data):
    employees.append(data)
    return data

def get_employees():
    return employees

def get_employee(empid):
    for e in employees:
        if e["empid"] == empid:
            return e
    return None

def update_employee(empid, data):
    for e in employees:
        if e["empid"] == empid:
            e.update(data)
            return e
    return None

def delete_employee(empid):
    for e in employees:
        if e["empid"] == empid:
            employees.remove(e)
            return True
    return False

def get_high_salary():
    return [e for e in employees if e["salary"] > 30000]

def get_highest_salary():
    if not employees:
        return None
    return max(employees, key=lambda e: e["salary"])
