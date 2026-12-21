from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_main () :

    test_data = [
        {"name":"Movie", "amount":1000 , "category":"Entertainment" , "date":"2026-12-12"},
        {"name":"Snacks", "amount":500 , "category":"Food" , "date":"2026-12-12"},
        {"name":"Arcade", "amount":1000 , "category":"Entertainment" , "date":"2026-12-12"}
    ]

    for i in range (3):
        response1 = client.post("/expenses" , json = test_data[i])

        assert response1.json() == {
            "id" : i+1 ,
            **test_data[i]
        }

    response2 = client.get("/expenses/1")
    assert response2.json() == {
        "id" : 1,
        **test_data[0]
    }

    response3 = client.delete("/expenses/1")
    assert response3.json() == {
        "id" : 1,
        **test_data[0]
    }

    response4 = client.get("/expenses/2")
    assert response4.json() == {
        "id" : 2,
        **test_data[1]
    }

    response5 = client.get("/expenses/1")
    assert response5.status_code == 404

    negative_expense = {"name":"Movie", "amount":-1000 , "category":"Entertainment" , "date":"2026-12-12"}
    response6 = client.post("/expenses",json = negative_expense )
    assert response6.status_code == 422 





