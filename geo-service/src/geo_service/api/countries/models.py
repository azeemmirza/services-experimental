from sqlalchemy import ForeignKey
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.orm import Mapped, mapped_column, relationship

from geo_service.api.languages.models import Language
from geo_service.database import Base


class CountryLanguage(Base):
    """A language spoken in a country."""

    __tablename__ = "country_languages"

    country_id: Mapped[int] = mapped_column(ForeignKey("countries.id"), primary_key=True)
    language_id: Mapped[int] = mapped_column(
        ForeignKey("languages.id"), primary_key=True, index=True
    )
    population_percent: Mapped[float | None]
    official_status: Mapped[str | None]

    language: Mapped[Language] = relationship(lazy="joined")
    code: AssociationProxy[str] = association_proxy("language", "code")
    name: AssociationProxy[str] = association_proxy("language", "name")


class Country(Base):
    __tablename__ = "countries"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(index=True)
    iso2: Mapped[str] = mapped_column(unique=True)
    iso3: Mapped[str] = mapped_column(unique=True)
    numeric_code: Mapped[str | None]
    phone_code: Mapped[str | None]
    capital: Mapped[str | None]
    currency: Mapped[str | None]
    currency_name: Mapped[str | None]
    currency_symbol: Mapped[str | None]
    tld: Mapped[str | None]
    native_name: Mapped[str | None]
    nationality: Mapped[str | None]
    region: Mapped[str | None] = mapped_column(index=True)
    subregion: Mapped[str | None]
    population: Mapped[int | None]
    area_sq_km: Mapped[float | None]
    latitude: Mapped[float | None]
    longitude: Mapped[float | None]
    emoji: Mapped[str | None]
    wikidata_id: Mapped[str | None]

    # Most widely spoken first.
    languages: Mapped[list[CountryLanguage]] = relationship(
        lazy="selectin",
        cascade="all, delete-orphan",
        order_by=[CountryLanguage.population_percent.desc(), CountryLanguage.language_id],
    )
