from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_rejects_unknown_channel():
    r = client.post("/triage", json={"id": "1", "text": "hi", "channel": "fax"})
    assert r.status_code == 422