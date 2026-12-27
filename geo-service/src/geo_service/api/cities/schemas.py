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


class CityIn(Input):
    country_id: Id
    state_id: Id | None = None
    name: Name
    type: Text | None = None
    native_name: Text | None = None
    population: Population | None = None
    latitude: Latitude | None = None
    longitude: Longitude | None = None
    timezone: Text | None = None
    wikidata_id: Text | None = None


CityPatch = partial("CityPatch", CityIn)


class CityOut(CityIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
