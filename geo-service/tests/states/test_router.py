def test_filters(client, country):
    canada = country("CA")
    by_code = client.get("/states", params={"country_code": "ca"}).json()
    assert by_code["total"] == 13
    assert by_code == client.get("/states", params={"country_id": canada["id"]}).json()


def test_create_replace_and_patch(client, country):
    country_id = country("US")["id"]
    body = {"name": "S", "country_id": country_id, "code": "ZZZ", "type": "state"}
    response = client.post("/states", json=body)
    assert response.status_code == 201
    url = f"/states/{response.json()['id']}"
    assert client.patch(url, json={"name": "T"}).json()["type"] == "state"
    replaced = client.put(url, json={"name": "U", "country_id": country_id}).json()
    assert (replaced["name"], replaced["type"]) == ("U", None)
    # Nothing depends on this state yet, so it can move.
    assert client.patch(url, json={"country_id": country("CA")["id"]}).status_code == 200


def test_country_must_exist(client):
    body = {"name": "X", "country_id": 99999999}
    assert client.post("/states", json=body).status_code == 422


def test_cannot_move_state_with_cities(client, country):
    city = client.get("/cities", params={"country_code": "CA"}).json()["items"][0]
    response = client.patch(f"/states/{city['state_id']}", json={"country_id": country("US")["id"]})
    assert response.status_code == 409
