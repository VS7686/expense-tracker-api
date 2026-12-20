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


next_id = 0 

@app.get("/health")
def health() :
    return {"status" : "Working"}

@app.post("/expenses")
def add_expense(expense : Expense) :
    global next_idid
    next_id += 1 
    expenses[next_id] = expense 
    return { "message" : "Expense Recorded",
            "ID" : next_id , 
            "expense" : expense}

@app.get("/expenses")
def list_expenses_all() :
    return expenses

@app.get("/expenses/{id}") 
def list_expense(id : int) :

    if id not in expenses :
        raise HTTPException(
            status_code= 404 ,
            detail= "Expense not found"
        )
    return { id : expenses[id]}

@app.put("/expenses/{exid}") 
def update_expense(id : int , expense : Expense) :

    if id not in expenses :
        raise HTTPException(
            status_code= 404 , 
            detail= "Expense not found"
        )

    expenses[id] = expense 

    return {"message" :"Expense Updated",
            "updated_expense" : expense }

@app.delete("/expenses/{id}")
def delete_expense(id : int) :

    if id not in expenses :
            raise HTTPException(
                status_code= 404 , 
                detail= "Expense not found"
            )
    
    deleted_expense = expenses[id]

    expenses.pop(id)

    return {"message" : "Expense deleted",
            "deleted_expense" : deleted_expense }

    


