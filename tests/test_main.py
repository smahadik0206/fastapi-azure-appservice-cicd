from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "success"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
    
def test_hello():
    response = client.get("/hello")
    assert response.status_code == 200
    assert response.json()["status"] == "Welcome to FastAPI!! YASH"

def test_reverse_number():
    response = client.post(
        "/reverse-number",
        json={"number": 12345}
    )

    assert response.status_code == 200
    assert response.json() == {
        "original_number": 12345,
        "reversed_number": 54321
    }


def test_reverse_number_with_trailing_zeros():
    response = client.post(
        "/reverse-number",
        json={"number": 1200}
    )

    assert response.status_code == 200
    assert response.json()["reversed_number"] == 21


def test_reverse_negative_number():
    response = client.post(
        "/reverse-number",
        json={"number": -1234}
    )

    assert response.status_code == 200
    assert response.json()["reversed_number"] == -4321


def test_reverse_single_digit():
    response = client.post(
        "/reverse-number",
        json={"number": 7}
    )

    assert response.status_code == 200
    assert response.json()["reversed_number"] == 7


def test_reverse_zero():
    response = client.post(
        "/reverse-number",
        json={"number": 0}
    )

    assert response.status_code == 200
    assert response.json()["reversed_number"] == 0


def test_reverse_number_invalid_input():
    response = client.post(
        "/reverse-number",
        json={"number": "abc"}
    )

    assert response.status_code == 422
