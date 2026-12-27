from typing import Annotated

from fastapi import Depends

from geo_service.api.cities.exceptions import CityNotFound
from geo_service.api.cities.models import City
from geo_service.dependencies import IdPath, SessionDep


def get_city(id: IdPath, session: SessionDep) -> City:
    city = session.get(City, id)
    if city is None:
        raise CityNotFound(id)
    return city


CityDep = Annotated[City, Depends(get_city)]
