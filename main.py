
from fastapi import FastAPI
from route.route import router

app = FastAPI()

app.include_router(router)

@app.get("/")
def home():
    return {"message": "Employee Management System Running"}
