from typing import Annotated

from fastapi import Depends

from geo_service.api.countries.exceptions import CountryNotFound
from geo_service.api.countries.models import Country
from geo_service.dependencies import IdPath, SessionDep


def get_country(id: IdPath, session: SessionDep) -> Country:
    country = session.get(Country, id)
    if country is None:
        raise CountryNotFound(id)
    return country


CountryDep = Annotated[Country, Depends(get_country)]
