import pytest
from app.api import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


class TestHealth:
    def test_health_returns_ok(self, client):
        resp = client.get("/health")
        assert resp.status_code == 200
        assert resp.get_json() == {"status": "ok"}


class TestCalculateEndpoint:
    def test_add(self, client):
        resp = client.post("/calculate", json={"operation": "add", "a": 3, "b": 7})
        assert resp.status_code == 200
        data = resp.get_json()
        assert data["result"] == 10
        assert data["operation"] == "add"

    def test_subtract(self, client):
        resp = client.post("/calculate", json={"operation": "subtract", "a": 10, "b": 4})
        assert resp.status_code == 200
        assert resp.get_json()["result"] == 6

    def test_multiply(self, client):
        resp = client.post("/calculate", json={"operation": "multiply", "a": 6, "b": 7})
        assert resp.status_code == 200
        assert resp.get_json()["result"] == 42

    def test_divide(self, client):
        resp = client.post("/calculate", json={"operation": "divide", "a": 15, "b": 3})
        assert resp.status_code == 200
        assert resp.get_json()["result"] == 5.0

    def test_power(self, client):
        resp = client.post("/calculate", json={"operation": "power", "a": 2, "b": 8})
        assert resp.status_code == 200
        assert resp.get_json()["result"] == 256

    def test_divide_by_zero(self, client):
        resp = client.post("/calculate", json={"operation": "divide", "a": 5, "b": 0})
        assert resp.status_code == 422
        assert "Cannot divide by zero" in resp.get_json()["error"]

    def test_unknown_operation(self, client):
        resp = client.post("/calculate", json={"operation": "modulo", "a": 5, "b": 2})
        assert resp.status_code == 400
        assert "Unknown operation" in resp.get_json()["error"]

    def test_missing_operand(self, client):
        resp = client.post("/calculate", json={"operation": "add", "a": 5})
        assert resp.status_code == 400
        assert "required" in resp.get_json()["error"]

    def test_non_json_body(self, client):
        resp = client.post("/calculate", data="not json", content_type="text/plain")
        assert resp.status_code in (400, 415)

    def test_non_numeric_operands(self, client):
        resp = client.post("/calculate", json={"operation": "add", "a": "x", "b": 2})
        assert resp.status_code == 400
        assert "numbers" in resp.get_json()["error"]


class TestSqrtEndpoint:
    def test_sqrt_valid(self, client):
        resp = client.post("/sqrt", json={"n": 16})
        assert resp.status_code == 200
        assert resp.get_json()["result"] == 4.0

    def test_sqrt_negative(self, client):
        resp = client.post("/sqrt", json={"n": -1})
        assert resp.status_code == 422
        assert "negative" in resp.get_json()["error"]

    def test_sqrt_missing_field(self, client):
        resp = client.post("/sqrt", json={})
        assert resp.status_code == 400
        assert resp.get_json()["error"]

    def test_sqrt_non_numeric(self, client):
        resp = client.post("/sqrt", json={"n": "abc"})
        assert resp.status_code == 400
