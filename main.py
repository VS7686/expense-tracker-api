from fastapi import FastAPI , HTTPException
from pydantic import BaseModel , Field
from datetime import date

app = FastAPI()

expenses = {}

class Expense(BaseModel) :

    name : str
    amount : float = Field(gt = 0)
    category : str
    date : date


exid = 0 

@app.get("/health")
def health() :
    return {"status" : "Working"}

@app.post("/expenses")
def add_expense(expense : Expense) :
    global exid
    exid += 1 
    expenses[exid] = expense 
    return { "message" : "Expense Recorded",
            "expense_ID" : exid , 
            "expense" : expense}

@app.get("/expenses")
def list_expenses_all() :
    return expenses

@app.get("/expenses/{exid}") 
def list_expense(exid : int) :

    if exid not in expenses :
        raise HTTPException(
            status_code= 404 ,
            detail= "Expense not found"
        )
    return { exid : expenses[exid]}

@app.put("/expenses/{exid}") 
def update_expense(exid : int , expense : Expense) :

    if exid not in expenses :
        raise HTTPException(
            status_code= 404 , 
            detail= "Expense not found"
        )

    expenses[exid] = expense 

    return "Expense Updated"

@app.delete("/expenses/{exid}")
def delete_expense(exid : int) :

    if exid not in expenses :
            raise HTTPException(
                status_code= 404 , 
                detail= "Expense not found"
            )
    
    expenses.pop(exid)

    return "Expense deleted"

    


