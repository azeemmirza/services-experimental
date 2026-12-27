from typing import Any

from sqlalchemy.orm import Session

from geo_service.api.cities.models import City
from geo_service.api.cities.schemas import CityIn, CityPatch
from geo_service.api.countries.exceptions import UnknownCountry
from geo_service.api.countries.models import Country
from geo_service.api.states.exceptions import StateNotInCountry, UnknownState
from geo_service.api.states.models import State
from geo_service.core.repository import save


def create(session: Session, body: CityIn) -> City:
    return _write(session, City(), body.model_dump())


def replace(session: Session, city: City, body: CityIn) -> City:
    return _write(session, city, body.model_dump())


def update(session: Session, city: City, body: CityPatch) -> City:
    return _write(session, city, body.model_dump(exclude_unset=True))


def _write(session: Session, city: City, values: dict[str, Any]) -> City:
    country_id = values.get("country_id", city.country_id)
    state_id = values.get("state_id", city.state_id)
    if session.get(Country, country_id) is None:
        raise UnknownCountry(country_id)
    if state_id is not None:
        state = session.get(State, state_id)
        if state is None:
            raise UnknownState(state_id)
        if state.country_id != country_id:
            raise StateNotInCountry(state_id, country_id)
    return save(session, city, values)
