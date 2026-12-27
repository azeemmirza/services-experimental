import pytest


@pytest.fixture
def language_ids(client):
    items = client.get("/languages", params={"limit": 3}).json()["items"]
    return [item["id"] for item in items]


def test_filters(client, country):
    assert country("us")["iso3"] == "USA"
    # "NA" must be read as Namibia, not as a missing value.
    assert country("NA")["name"] == "Namibia"
    assert client.get("/countries", params={"q": "%"}).json()["total"] == 0


def test_lists_languages_most_spoken_first(country):
    languages = country("PK")["languages"]
    urdu = languages[0]
    assert (urdu["code"], urdu["name"], urdu["official_status"]) == ("ur", "Urdu", "official")
    percents = [language["population_percent"] for language in languages]
    assert percents == sorted(percents, reverse=True)


def test_filter_by_language(client):
    page = client.get("/countries", params={"language": "UR", "limit": 500}).json()
    assert page["total"] == len(page["items"]) > 1
    assert "PK" in {item["iso2"] for item in page["items"]}
    assert all("ur" in {lang["code"] for lang in item["languages"]} for item in page["items"])


def test_create_replace_and_patch(client, language_ids):
    a, b, c = language_ids
    body = {
        "name": "Testland",
        "iso2": "zz",
        "iso3": "zzz",
        "capital": "Test City",
        "languages": [
            {"language_id": a, "population_percent": 10},
            {"language_id": b, "population_percent": 90, "official_status": "official"},
        ],
    }
    response = client.post("/countries", json=body)
    assert response.status_code == 201
    created = response.json()
    assert created["iso2"] == "ZZ"
    assert [lang["language_id"] for lang in created["languages"]] == [b, a]
    url = f"/countries/{created['id']}"

    # PATCH keeps the fields it is not given, languages included.
    patched = client.patch(url, json={"population": 5}).json()
    assert patched == created | {"population": 5}

    # A given language list replaces the old one, including for languages in both.
    patched = client.patch(url, json={"languages": [{"language_id": b}, {"language_id": c}]}).json()
    assert [
        (lang["language_id"], lang["population_percent"], lang["official_status"])
        for lang in patched["languages"]
    ] == [(b, None, None), (c, None, None)]
    assert client.get(url).json() == patched

    # PUT clears what it is not given.
    replaced = client.put(url, json={"name": "New", "iso2": "ZZ", "iso3": "ZZZ"}).json()
    assert (replaced["name"], replaced["capital"], replaced["languages"]) == ("New", None, [])
    assert client.get(url).json() == replaced


def test_validation(client, country, language_ids):
    us = country("US")
    url = f"/countries/{us['id']}"
    language = {"language_id": language_ids[0]}
    for body in (
        {"name": None},
        {"iso2": "USA"},
        {"latitude": 91},
        {"nmae": "typo"},
        {"languages": None},
        {"languages": [language, language]},
        {"languages": [{"language_id": 99999999}]},
        {"languages": [language | {"population_percent": 101}]},
        {"languages": [language | {"official_status": "maybe"}]},
    ):
        assert client.patch(url, json=body).status_code == 422, body
    assert client.patch(url, json={"iso2": "CA"}).status_code == 409
    assert client.get(url).json() == us
