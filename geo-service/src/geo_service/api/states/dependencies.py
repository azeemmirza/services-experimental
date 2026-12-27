from typing import Annotated

from fastapi import Depends

from geo_service.api.states.exceptions import StateNotFound
from geo_service.api.states.models import State
from geo_service.dependencies import IdPath, SessionDep


def get_state(id: IdPath, session: SessionDep) -> State:
    state = session.get(State, id)
    if state is None:
        raise StateNotFound(id)
    return state


StateDep = Annotated[State, Depends(get_state)]
