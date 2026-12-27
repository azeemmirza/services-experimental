from fastapi import APIRouter, status

from geo_service.api.cities import repository, service
from geo_service.api.cities.dependencies import CityDep
from geo_service.api.cities.schemas import CityIn, CityOut, CityPatch
from geo_service.core.schemas import Page
from geo_service.dependencies import IdFilter, PaginationDep, Search, SessionDep

router = APIRouter(prefix="/cities", tags=["cities"])


@router.get("", response_model=Page[CityOut])
def list_cities(
    session: SessionDep,
    page: PaginationDep,
    q: Search = None,
    country_id: IdFilter = None,
    country_code: str | None = None,
    state_id: IdFilter = None,
):
    return repository.search(
        session,
        page,
        q=q,
        country_id=country_id,
        country_code=country_code,
        state_id=state_id,
    )


@router.get("/{id}", response_model=CityOut)
def get_city(city: CityDep):
    return city


@router.post("", response_model=CityOut, status_code=status.HTTP_201_CREATED)
def create_city(body: CityIn, session: SessionDep):
    return service.create(session, body)


@router.put("/{id}", response_model=CityOut)
def replace_city(city: CityDep, body: CityIn, session: SessionDep):
    return service.replace(session, city, body)


@router.patch("/{id}", response_model=CityOut)
def update_city(city: CityDep, body: CityPatch, session: SessionDep):
    return service.update(session, city, body)
