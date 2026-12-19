from fastapi import FastAPI 
from pydantic import BaseModel

app = FastAPI()

expenses = []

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
def add_expense(expense : Expense) :
    expenses.append(expense)
    return { "message" : "Expense Recorded",
            "Expense" : expense}

@app.get("/expenses") 
def retrive_expense() :
    return expenses


