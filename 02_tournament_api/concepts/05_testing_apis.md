# Testing APIs

## Why Test APIs?

Before deploying:
- Does the endpoint return the right data?
- Does validation work?
- Do error cases return proper errors?
- Did my changes break something else?

## FastAPI Test Client

FastAPI comes with a test client:

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello"}
```

## Testing GET Endpoints

```python
def test_list_players():
    response = client.get("/players")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_player():
    response = client.get("/players/1")
    assert response.status_code == 200
    data = response.json()
    assert "name" in data
    assert "ranking" in data

def test_get_nonexistent_player():
    response = client.get("/players/99999")
    assert response.status_code == 404
```

## Testing POST Endpoints

```python
def test_create_player():
    player_data = {
        "name": "Sinner",
        "country": "ITA",
        "ranking": 1
    }
    response = client.post("/players", json=player_data)

    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Sinner"
    assert "id" in data  # Server should assign an ID

def test_create_player_invalid_data():
    # Missing required field
    response = client.post("/players", json={"name": "Test"})
    assert response.status_code == 422  # Validation error
```

## Testing with Fixtures

```python
import pytest
from fastapi.testclient import TestClient
from main import app

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture
def sample_player():
    return {
        "name": "Test Player",
        "country": "TST",
        "ranking": 100
    }

def test_create_player(client, sample_player):
    response = client.post("/players", json=sample_player)
    assert response.status_code == 201
```

## Testing Query Parameters

```python
def test_filter_by_surface():
    response = client.get("/matches?surface=Clay")
    assert response.status_code == 200
    for match in response.json():
        assert match["surface"] == "Clay"

def test_pagination():
    response = client.get("/players?limit=5&offset=0")
    assert response.status_code == 200
    assert len(response.json()) <= 5
```

## Testing Error Responses

```python
def test_invalid_id_type():
    response = client.get("/players/not-a-number")
    assert response.status_code == 422

def test_delete_nonexistent():
    response = client.delete("/players/99999")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()
```

## Testing Headers

```python
def test_json_content_type():
    response = client.get("/players")
    assert response.headers["content-type"] == "application/json"

def test_with_auth_header():
    headers = {"Authorization": "Bearer fake-token"}
    response = client.get("/protected", headers=headers)
    # Test behavior with/without auth
```

## Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific file
pytest tests/test_players.py

# Run specific test
pytest tests/test_players.py::test_create_player

# Stop on first failure
pytest -x
```

## Test Organization

```
02_tournament_api/
├── project/
│   ├── main.py
│   ├── models/
│   └── routes/
└── tests/
    ├── test_players.py
    ├── test_tournaments.py
    └── test_matches.py
```

## Common Assertions

```python
# Status codes
assert response.status_code == 200
assert response.status_code == 201  # Created
assert response.status_code == 204  # No Content
assert response.status_code == 400  # Bad Request
assert response.status_code == 404  # Not Found
assert response.status_code == 422  # Validation Error

# Response body
data = response.json()
assert data["name"] == "expected"
assert "id" in data
assert len(data["items"]) == 5
assert isinstance(data, list)
assert data["count"] > 0
```

## Tips

1. **Test both happy path and errors** - Don't just test success cases
2. **Use descriptive test names** - `test_create_player_with_invalid_ranking`
3. **Keep tests independent** - Each test should work alone
4. **Test edge cases** - Empty lists, missing fields, boundary values

---

**Now you know how to verify your API works correctly!**
