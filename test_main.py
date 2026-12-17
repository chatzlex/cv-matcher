from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_parse_finds_skills():
    response = client.post("/parse", json={"text": "I know Python. I also use SQL, and C."})
    assert response.status_code == 200
    assert response.json()["skills"] == ["c", "python", "sql"]


def test_match_known_example():
    response = client.post(
        "/match",
        json={
            "cv_text": "python, sql, java",
            "job_text": "python, sql, docker",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["common_skills"] == ["python", "sql"]
    assert data["missing_skills"] == ["docker"]
    assert data["match_percentage"] == 66.67


def test_match_no_skills_in_job():
    response = client.post(
        "/match",
        json={
            "cv_text": "python, sql",
            "job_text": "We need a friendly person",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["common_skills"] == []
    assert data["missing_skills"] == []
    assert data["match_percentage"] == 0


def test_parse_tricky_skills_and_duplicates():
    response = client.post(
        "/parse",
        json={"text": "Works with Node.js, C++, and Python. Also knows Python!"},
    )
    assert response.status_code == 200
    assert response.json()["skills"] == ["c++", "node.js", "python"]


def test_parse_leading_dot():
    response = client.post("/parse", json={"text": "I use .python and SQL."})
    assert response.status_code == 200
    assert response.json()["skills"] == ["python", "sql"]