from sqlalchemy import ForeignKey, Index, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from geo_service.database import Base


class State(Base):
    __tablename__ = "states"
    __table_args__ = (
        UniqueConstraint("country_id", "code"),
        Index(None, "country_id", "name"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    country_id: Mapped[int] = mapped_column(ForeignKey("countries.id"))
    name: Mapped[str] = mapped_column(index=True)
    code: Mapped[str | None]
    iso3166_2: Mapped[str | None]
    type: Mapped[str | None]
    native_name: Mapped[str | None]
    population: Mapped[int | None]
    latitude: Mapped[float | None]
    longitude: Mapped[float | None]
    timezone: Mapped[str | None]
    wikidata_id: Mapped[str | None]
