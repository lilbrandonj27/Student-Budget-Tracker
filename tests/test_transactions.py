from datetime import date
from tests.conftest import register

def test_add_edit_delete_transaction(client):
    register(client)
    data={"kind":"expense","amount":"24.50","category":"Food","occurred_on":date.today().isoformat(),"description":"Lunch"}
    response=client.post("/transactions/new",data=data,follow_redirects=True)
    assert b"24.50" in response.data
    response=client.post("/transactions/1/edit",data={**data,"amount":"29.00"},follow_redirects=True)
    assert b"29.00" in response.data
    response=client.post("/transactions/1/delete",follow_redirects=True)
    assert b"No transactions" in response.data

def test_csv_export_requires_login(client):
    response=client.get("/transactions/export.csv")
    assert response.status_code in (302,401)

def test_user_cannot_edit_another_users_transaction(client):
    register(client,"one@example.com")
    client.post("/transactions/new",data={"kind":"expense","amount":"5","category":"Food","occurred_on":date.today().isoformat()})
    client.post("/auth/logout")
    register(client,"two@example.com")
    assert client.get("/transactions/1/edit").status_code==404
