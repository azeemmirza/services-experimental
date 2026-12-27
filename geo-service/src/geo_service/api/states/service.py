from typing import Any

from sqlalchemy.orm import Session

from geo_service.api.cities import repository as cities_repository
from geo_service.api.countries.exceptions import UnknownCountry
from geo_service.api.countries.models import Country
from geo_service.api.states.exceptions import StateHasCities
from geo_service.api.states.models import State
from geo_service.api.states.schemas import StateIn, StatePatch
from geo_service.core.repository import save


def create(session: Session, body: StateIn) -> State:
    return _write(session, State(), body.model_dump())


def replace(session: Session, state: State, body: StateIn) -> State:
    return _write(session, state, body.model_dump())


def update(session: Session, state: State, body: StatePatch) -> State:
    return _write(session, state, body.model_dump(exclude_unset=True))


def _write(session: Session, state: State, values: dict[str, Any]) -> State:
    country_id = values.get("country_id", state.country_id)
    if country_id != state.country_id:
        if session.get(Country, country_id) is None:
            raise UnknownCountry(country_id)
        # Moving the state would leave its cities pointing at the old country.
        if state.id is not None and cities_repository.exist_in_state(session, state.id):
            raise StateHasCities(state.id)
    return save(session, state, values)
