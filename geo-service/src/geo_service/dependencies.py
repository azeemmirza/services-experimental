from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends, Path, Query
from sqlalchemy.orm import Session

from geo_service.core.schemas import MAX_INT, Pagination
from geo_service.database import SessionLocal


def get_session() -> Iterator[Session]:
    with SessionLocal() as session:
        yield session


def get_pagination(
    limit: Annotated[int, Query(ge=1, le=500)] = 50,
    offset: Annotated[int, Query(ge=0, le=MAX_INT)] = 0,
) -> Pagination:
    return Pagination(limit=limit, offset=offset)


SessionDep = Annotated[Session, Depends(get_session)]
PaginationDep = Annotated[Pagination, Depends(get_pagination)]
IdPath = Annotated[int, Path(ge=1, le=MAX_INT)]
IdFilter = Annotated[int | None, Query(ge=1, le=MAX_INT)]
Search = Annotated[str | None, Query(description="Case-insensitive match on part of the name")]
