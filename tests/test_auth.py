from datetime import date
from tests.conftest import register

def test_registration_creates_account_and_dashboard(client):
    response=register(client)
    assert response.status_code==200
    assert b"Transactions" in response.data

def test_duplicate_email_is_rejected(client):
    register(client)
    client.post("/auth/logout", follow_redirects=True)
    response=client.post("/auth/register",data={"name":"Other","email":"student@example.com","password":"password123"},follow_redirects=True)
    assert b"already exists" in response.data

def test_login_and_logout(client):
    register(client)
    client.post("/auth/logout",follow_redirects=True)
    response=client.post("/auth/login",data={"email":"student@example.com","password":"password123"},follow_redirects=True)
    assert response.status_code==200
    assert b"Transactions" in response.data
