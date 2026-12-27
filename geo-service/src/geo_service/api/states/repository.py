from sqlalchemy import select
from sqlalchemy.orm import Session

from geo_service.api.countries.models import Country
from geo_service.api.states.models import State
from geo_service.core.repository import paginate
from geo_service.core.schemas import Page, Pagination


def search(
    session: Session,
    page: Pagination,
    *,
    q: str | None,
    country_id: int | None,
    country_code: str | None,
) -> Page:
    query = select(State)
    if q:
        query = query.where(State.name.icontains(q, autoescape=True))
    if country_id:
        query = query.where(State.country_id == country_id)
    if country_code:
        query = query.join(Country).where(Country.iso2 == country_code.upper())
    return paginate(session, query, State, page)
