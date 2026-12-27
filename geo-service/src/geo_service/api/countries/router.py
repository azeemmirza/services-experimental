from typing import Annotated

from fastapi import APIRouter, Query, status

from geo_service.api.countries import repository, service
from geo_service.api.countries.dependencies import CountryDep
from geo_service.api.countries.schemas import CountryIn, CountryOut, CountryPatch
from geo_service.core.schemas import Page
from geo_service.dependencies import PaginationDep, Search, SessionDep

router = APIRouter(prefix="/countries", tags=["countries"])

LanguageFilter = Annotated[
    str | None, Query(description="Code of a language spoken in the country, e.g. `ur`")
]


@router.get("", response_model=Page[CountryOut])
def list_countries(
    session: SessionDep,
    page: PaginationDep,
    q: Search = None,
    iso2: str | None = None,
    iso3: str | None = None,
    region: str | None = None,
    language: LanguageFilter = None,
):
    return repository.search(
        session,
        page,
        q=q,
        iso2=iso2,
        iso3=iso3,
        region=region,
        language=language,
    )


@router.get("/{id}", response_model=CountryOut)
def get_country(country: CountryDep):
    return country


@router.post("", response_model=CountryOut, status_code=status.HTTP_201_CREATED)
def create_country(body: CountryIn, session: SessionDep):
    return service.create(session, body)


@router.put("/{id}", response_model=CountryOut)
def replace_country(country: CountryDep, body: CountryIn, session: SessionDep):
    return service.replace(session, country, body)


@router.patch("/{id}", response_model=CountryOut)
def update_country(country: CountryDep, body: CountryPatch, session: SessionDep):
    return service.update(session, country, body)
