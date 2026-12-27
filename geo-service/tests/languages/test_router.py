def test_filters(client):
    page = client.get("/languages", params={"country_code": "ch", "limit": 500}).json()
    assert {"de", "fr", "it", "rm"} <= {item["code"] for item in page["items"]}
    assert client.get("/languages", params={"q": "urd"}).json()["total"] >= 1
    [urdu] = client.get("/languages", params={"code": "UR"}).json()["items"]
    assert urdu["name"] == "Urdu"


def test_create_replace_and_patch(client):
    response = client.post("/languages", json={"code": "QAA", "name": "Test"})
    assert response.status_code == 201
    language = response.json()
    assert language["code"] == "qaa"
    url = f"/languages/{language['id']}"
    assert client.patch(url, json={"name": "Renamed"}).json() == language | {"name": "Renamed"}
    assert client.put(url, json={"code": "qab", "name": "New"}).json()["code"] == "qab"
    assert client.put(url, json={"name": "New"}).status_code == 422
    assert client.patch(url, json={"code": "ur"}).status_code == 409
