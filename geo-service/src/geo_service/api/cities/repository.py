from sqlalchemy import select
from sqlalchemy.orm import Session

from geo_service.api.cities.models import City
from geo_service.api.countries.models import Country
from geo_service.core.repository import paginate
from geo_service.core.schemas import Page, Pagination


def search(
    session: Session,
    page: Pagination,
    *,
    q: str | None,
    country_id: int | None,
    country_code: str | None,
    state_id: int | None,
) -> Page:
    query = select(City)
    if q:
        query = query.where(City.name.icontains(q, autoescape=True))
    if country_id:
        query = query.where(City.country_id == country_id)
    if country_code:
        query = query.join(Country).where(Country.iso2 == country_code.upper())
    if state_id:
        query = query.where(City.state_id == state_id)
    return paginate(session, query, City, page)


def exist_in_state(session: Session, state_id: int) -> bool:
    return session.scalar(select(City.id).where(City.state_id == state_id).limit(1)) is not None
