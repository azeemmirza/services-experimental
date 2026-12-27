from typing import Any

from sqlalchemy.orm import Session

from geo_service.api.countries.models import Country, CountryLanguage
from geo_service.api.countries.schemas import CountryIn, CountryPatch
from geo_service.api.languages import repository as languages_repository
from geo_service.api.languages.exceptions import UnknownLanguage
from geo_service.core.repository import save


def create(session: Session, body: CountryIn) -> Country:
    return _write(session, Country(), body.model_dump())


def replace(session: Session, country: Country, body: CountryIn) -> Country:
    return _write(session, country, body.model_dump())


def update(session: Session, country: Country, body: CountryPatch) -> Country:
    return _write(session, country, body.model_dump(exclude_unset=True))


def _write(session: Session, country: Country, values: dict[str, Any]) -> Country:
    if "languages" in values:
        ids = {language["language_id"] for language in values["languages"]}
        if missing := ids - languages_repository.existing_ids(session, ids):
            raise UnknownLanguage(min(missing))
        values["languages"] = [
            CountryLanguage(
                language_id=language["language_id"],
                population_percent=language.get("population_percent"),
                official_status=language.get("official_status"),
            )
            for language in values["languages"]
        ]
    save(session, country, values)
    session.refresh(country, ["languages"])  # reload in the relationship's order
    return country
