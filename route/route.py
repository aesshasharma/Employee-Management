
from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from controller import controller

router = APIRouter()

class Employee(BaseModel):
    empid: int
    name: str
    department: str
    salary: float
    experience: int

class EmployeeUpdate(BaseModel):
    name: Optional[str] = None
    department: Optional[str] = None
    salary: Optional[float] = None
    experience: Optional[int] = None

@router.post("/add")
def add(data: Employee):
    return controller.add_employee(data)

@router.get("/employees")
def get():
    return controller.get_employees()

@router.get("/employee/{empid}")
def get_one(empid: int):
    return controller.get_employee(empid)

@router.put("/update/{empid}")
def update(empid: int, data: EmployeeUpdate):
    return controller.update_employee(empid, data)

@router.delete("/delete/{empid}")
def delete(empid: int):
    return controller.delete_employee(empid)

@router.get("/highsalary")
def high_salary():
    return controller.get_high_salary()

@router.get("/highest")
def highest():
    return controller.get_highest_salary()
