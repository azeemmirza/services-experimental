def test_filters_and_pagination(client, country):
    page = client.get("/cities", params={"country_code": "us", "q": "springf", "limit": 2}).json()
    assert len(page["items"]) == 2
    assert page["total"] > 2
    assert all(city["country_id"] == country("US")["id"] for city in page["items"])


def test_create_replace_and_patch(client):
    state = client.get("/states", params={"country_code": "CA"}).json()["items"][0]
    body = {"name": "C", "country_id": state["country_id"], "state_id": state["id"]}
    response = client.post("/cities", json=body)
    assert response.status_code == 201
    url = f"/cities/{response.json()['id']}"
    assert client.patch(url, json={"state_id": None}).json()["state_id"] is None
    replaced = client.put(url, json={"name": "D", "country_id": state["country_id"]})
    assert replaced.json()["name"] == "D"


def test_state_must_be_in_country(client, country):
    city = client.get("/cities", params={"country_code": "CA"}).json()["items"][0]
    us_id = country("US")["id"]
    body = {"name": "X", "country_id": us_id, "state_id": city["state_id"]}
    assert client.post("/cities", json=body).status_code == 422
    assert client.patch(f"/cities/{city['id']}", json={"country_id": us_id}).status_code == 422
    assert client.patch(f"/cities/{city['id']}", json={"state_id": 99999999}).status_code == 422
