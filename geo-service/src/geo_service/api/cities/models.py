from sqlalchemy import ForeignKey, Index
from sqlalchemy.orm import Mapped, mapped_column

from geo_service.database import Base


class City(Base):
    __tablename__ = "cities"
    __table_args__ = (
        Index(None, "country_id", "name"),
        Index(None, "state_id", "name"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    country_id: Mapped[int] = mapped_column(ForeignKey("countries.id"))
    # Nullable: a few cities in the source data belong to no state.
    state_id: Mapped[int | None] = mapped_column(ForeignKey("states.id"))
    name: Mapped[str] = mapped_column(index=True)
    type: Mapped[str | None]
    native_name: Mapped[str | None]
    population: Mapped[int | None]
    latitude: Mapped[float | None]
    longitude: Mapped[float | None]
    timezone: Mapped[str | None]
    wikidata_id: Mapped[str | None]
