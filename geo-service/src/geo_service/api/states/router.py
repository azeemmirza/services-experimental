from fastapi import APIRouter, status

from geo_service.api.states import repository, service
from geo_service.api.states.dependencies import StateDep
from geo_service.api.states.schemas import StateIn, StateOut, StatePatch
from geo_service.core.schemas import Page
from geo_service.dependencies import IdFilter, PaginationDep, Search, SessionDep

router = APIRouter(prefix="/states", tags=["states"])


@router.get("", response_model=Page[StateOut])
def list_states(
    session: SessionDep,
    page: PaginationDep,
    q: Search = None,
    country_id: IdFilter = None,
    country_code: str | None = None,
):
    return repository.search(
        session,
        page,
        q=q,
        country_id=country_id,
        country_code=country_code,
    )


@router.get("/{id}", response_model=StateOut)
def get_state(state: StateDep):
    return state


@router.post("", response_model=StateOut, status_code=status.HTTP_201_CREATED)
def create_state(body: StateIn, session: SessionDep):
    return service.create(session, body)


@router.put("/{id}", response_model=StateOut)
def replace_state(state: StateDep, body: StateIn, session: SessionDep):
    return service.replace(session, state, body)


@router.patch("/{id}", response_model=StateOut)
def update_state(state: StateDep, body: StatePatch, session: SessionDep):
    return service.update(session, state, body)
