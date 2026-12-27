from typing import Annotated, Literal

from pydantic import AfterValidator, ConfigDict, Field, StringConstraints

from geo_service.core.schemas import (
    Id,
    Input,
    Latitude,
    Longitude,
    Name,
    Population,
    Text,
    partial,
)

Iso2 = Annotated[str, StringConstraints(to_upper=True, pattern=r"^[A-Za-z]{2}$")]
Iso3 = Annotated[str, StringConstraints(to_upper=True, pattern=r"^[A-Za-z]{3}$")]
Area = Annotated[float, Field(ge=0, allow_inf_nan=False)]
Percent = Annotated[float, Field(ge=0, le=100)]


class CountryLanguageIn(Input):
    language_id: Id
    population_percent: Percent | None = None
    official_status: Literal["official", "de_facto_official", "official_regional"] | None = None


class CountryLanguageOut(CountryLanguageIn):
    model_config = ConfigDict(from_attributes=True)
    code: str
    name: str


def reject_duplicates(languages: list[CountryLanguageIn]) -> list[CountryLanguageIn]:
    if len({language.language_id for language in languages}) != len(languages):
        raise ValueError("each language may be listed only once")
    return languages


# On the type rather than the model, so that the PATCH schema gets the check too.
CountryLanguages = Annotated[
    list[CountryLanguageIn], Field(max_length=1000), AfterValidator(reject_duplicates)
]


class CountryIn(Input):
    name: Name
    iso2: Iso2
    iso3: Iso3
    numeric_code: Text | None = None
    phone_code: Text | None = None
    capital: Text | None = None
    currency: Text | None = None
    currency_name: Text | None = None
    currency_symbol: Text | None = None
    tld: Text | None = None
    native_name: Text | None = None
    nationality: Text | None = None
    region: Text | None = None
    subregion: Text | None = None
    population: Population | None = None
    area_sq_km: Area | None = None
    latitude: Latitude | None = None
    longitude: Longitude | None = None
    emoji: Text | None = None
    wikidata_id: Text | None = None
    languages: CountryLanguages = []


CountryPatch = partial("CountryPatch", CountryIn)


class CountryOut(CountryIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
    languages: list[CountryLanguageOut]
