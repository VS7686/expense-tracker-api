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

class ExpenseOut(Expense) :
    id : int 


next_id = 0 

@app.get("/health")
def health() :
    return {"status" : "Working"}

@app.post("/expenses" , response_model= ExpenseOut)
def add_expense(expense : Expense) :
    global next_id
    next_id += 1 
    expenses[next_id] = expense 
    return ExpenseOut( id = next_id , **expense.model_dump()) 

@app.get("/expenses", response_model = list[ExpenseOut])
def list_expenses_all() :
    return [ ExpenseOut(id = expense_id , **expense.model_dump())
            for expense_id , expense in expenses.items()]

@app.get("/expenses/{id}", response_model= ExpenseOut) 
def list_expense(id : int) :

    if id not in expenses :
        raise HTTPException(
            status_code= 404 ,
            detail= "Expense not found"
        )

    exp = expenses[id]
    return ExpenseOut(id = id ,**exp.model_dump() )

@app.put("/expenses/{id}", response_model= ExpenseOut) 
def update_expense(id : int , expense : Expense) :

    if id not in expenses :
        raise HTTPException(
            status_code= 404 , 
            detail= "Expense not found"
        )

    expenses[id] = expense 

    return ExpenseOut( id = id , **expense.model_dump()) 

@app.delete("/expenses/{id}", response_model= ExpenseOut)
def delete_expense(id : int) :

    if id not in expenses :
            raise HTTPException(
                status_code= 404 , 
                detail= "Expense not found"
            )
    
    deleted_expense = expenses[id]

    expenses.pop(id)

    return ExpenseOut( id = id , **deleted_expense.model_dump()) 

    


