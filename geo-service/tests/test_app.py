import pytest


def test_health_has_request_id(client):
    response = client.get("/health")
    assert response.json() == {"status": "ok"}
    assert response.headers["X-Request-ID"]


@pytest.mark.parametrize("path", ["countries", "states", "cities", "languages"])
def test_missing_and_invalid_ids(client, path):
    response = client.get(f"/{path}/99999999")
    assert response.status_code == 404
    assert "99999999 not found" in response.json()["detail"]
    assert client.patch(f"/{path}/99999999", json={}).status_code == 404
    assert client.get(f"/{path}/{10**30}").status_code == 422
