from sqlalchemy import select
from sqlalchemy.orm import Session

from geo_service.api.countries.models import Country, CountryLanguage
from geo_service.api.languages.models import Language
from geo_service.core.repository import paginate
from geo_service.core.schemas import Page, Pagination


def search(
    session: Session,
    page: Pagination,
    *,
    q: str | None,
    iso2: str | None,
    iso3: str | None,
    region: str | None,
    language: str | None,
) -> Page:
    query = select(Country)
    if q:
        query = query.where(Country.name.icontains(q, autoescape=True))
    if iso2:
        query = query.where(Country.iso2 == iso2.upper())
    if iso3:
        query = query.where(Country.iso3 == iso3.upper())
    if region:
        query = query.where(Country.region == region)
    if language:
        query = query.where(
            Country.languages.any(CountryLanguage.language.has(Language.code == language.lower()))
        )
    return paginate(session, query, Country, page)
