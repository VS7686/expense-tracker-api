from fastapi.testclient import TestClient
from main import app
import pytest
import main


client = TestClient(app)

def create_expense(name = "Movie" , amount = 1000 , category = "Entertainment" , date = "2026-12-12" ) :
    data = { "name" : name , "amount" : amount, "category":category , "date" : date} 
    return client.post("/expenses" , json = data).json()

@pytest.fixture(autouse = True) 
def reset_expenses() :
    main.expenses.clear()
    main.next_id = 0


def test_post () :

    for i in range(3) :
        response = create_expense("Snacks" , 1000, "Food" , "2026-12-22")
        assert response == {"id": i + 1 , "name" : "Snacks" , "amount" : 1000 ,"category" : "Food", "date"  : "2026-12-22"}


def test_get () :
    response1 = create_expense("Snacks" , 1000, "Food" , "2026-12-22")
    response2 = client.get("/expenses/1")
    assert response2.json() == response1

def test_delete () :
    response1 = create_expense("Snacks" , 1000, "Food" , "2026-12-22")
    response2 = client.delete("/expenses/1")
    assert response2.json() == response1
    response3 = client.get("/expenses/1")
    assert response3.status_code == 404

def test_neg_expense() :
    data = {"name" : "Snacks" , "amount" : -1000 ,"category" : "Food", "date"  : "2026-12-22"}
    response2 = client.post("/expenses",json = data )
    assert response2.status_code == 422 

def test_put () :
    response1 = create_expense("Snacks" , 1000, "Food" , "2026-12-22")
    test_data = {"name":"Dinner", "amount":2000 , "category":"Food" , "date":"2026-12-12"}
    response2 = client.put("/expenses/1" , json = test_data)
    assert response2.json() == {
        "id" : 1,
        **test_data 
    }

def test_get_all () :
    response1 = create_expense("Snacks" , 1000, "Food" , "2026-12-22")
    response2 = create_expense("Movie" , 1000, "Entertainment" , "2026-12-22")
    response3 = client.get("/expenses")

    assert response3.json() == [
        response1, response2
    ]




