from collections.abc import Collection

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
    code: str | None,
    country_code: str | None,
) -> Page:
    query = select(Language)
    if q:
        query = query.where(Language.name.icontains(q, autoescape=True))
    if code:
        query = query.where(Language.code == code.lower())
    if country_code:
        query = (
            query.join(CountryLanguage, CountryLanguage.language_id == Language.id)
            .join(Country, Country.id == CountryLanguage.country_id)
            .where(Country.iso2 == country_code.upper())
        )
    return paginate(session, query, Language, page)


def existing_ids(session: Session, ids: Collection[int]) -> set[int]:
    return set(session.scalars(select(Language.id).where(Language.id.in_(ids))))
