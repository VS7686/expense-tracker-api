from fastapi import FastAPI 
from pydantic import BaseModel

app = FastAPI()

@app.get("/") 
def home() :
    return {"Name":"Vishesh Shandilya"}

@app.get("/health")
def health() :
    return {"Status" : "Working"}

class Expense(BaseModel) :

    name : str
    amount : float 

@app.post("/expenses")
def expense(expense : Expense) :
    return "Expense recorded"
