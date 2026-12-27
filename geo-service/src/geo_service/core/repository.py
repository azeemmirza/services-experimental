"""Queries shared by every domain's repository."""

from typing import Any

from sqlalchemy import Select, func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from geo_service.core.schemas import Page, Pagination
from geo_service.database import Base
from geo_service.exceptions import ConflictError


def paginate(session: Session, query: Select, model: Any, page: Pagination) -> Page:
    total = session.scalar(select(func.count()).select_from(query.subquery()))
    rows = session.scalars(
        query.order_by(model.name, model.id).limit(page.limit).offset(page.offset)
    ).all()
    return Page(items=rows, total=total, limit=page.limit, offset=page.offset)


def save[M: Base](session: Session, record: M, values: dict[str, Any]) -> M:
    for key, value in values.items():
        setattr(record, key, value)
    session.add(record)
    try:
        session.commit()
    except IntegrityError as error:
        session.rollback()
        raise ConflictError(f"Conflicts with existing data: {error.orig}") from error
    return record
