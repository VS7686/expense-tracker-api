from fastapi import FastAPI 
from pydantic import BaseModel

app = FastAPI()

expenses = []

class Expense(BaseModel) :

    name : str
    amount : float 

@app.get("/") 
def home() :
    return {"name":"Vishesh Shandilya"}

@app.get("/health")
def health() :
    return {"status" : "Working"}

@app.post("/expenses")
def add_expense(expense : Expense) :
    expenses.append(expense)
    return { "message" : "Expense Recorded",
            "expense" : expense}

@app.get("/expenses") 
def list_expenses() :
    return expenses


