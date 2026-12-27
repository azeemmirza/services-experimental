from pydantic import ConfigDict

from geo_service.core.schemas import (
    Id,
    Input,
    Latitude,
    Longitude,
    Name,
    Population,
    Text,
    partial,
)


class StateIn(Input):
    country_id: Id
    name: Name
    code: Name | None = None
    iso3166_2: Text | None = None
    type: Text | None = None
    native_name: Text | None = None
    population: Population | None = None
    latitude: Latitude | None = None
    longitude: Longitude | None = None
    timezone: Text | None = None
    wikidata_id: Text | None = None


StatePatch = partial("StatePatch", StateIn)


class StateOut(StateIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
