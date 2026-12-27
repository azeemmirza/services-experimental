import pytest
from alembic import command
from sqlalchemy import select
from sqlalchemy.orm import Session

from geo_service.api.cities.models import City
from geo_service.api.cities.schemas import CityOut
from geo_service.api.countries.models import Country
from geo_service.api.countries.schemas import CountryOut
from geo_service.api.languages.models import Language
from geo_service.api.languages.schemas import LanguageOut
from geo_service.api.states.models import State
from geo_service.api.states.schemas import StateOut
from geo_service.database import build_engine
from scripts.seed import NotEmptyError, SeedError, seed

COUNTS = {
    "languages": 738,
    "countries": 250,
    "country_languages": 1552,
    "states": 5327,
    "cities": 178546,
}


def test_migrations_match_models_and_reverse(make_database):
    _, config = make_database()
    command.check(config)
    command.downgrade(config, "base")


def test_seed_needs_migrated_database(tmp_path):
    with pytest.raises(SeedError, match="alembic upgrade head"):
        seed(build_engine(f"sqlite:///{tmp_path}/empty.db"))


def test_reset_discards_changes(make_database):
    engine, _ = make_database()
    assert seed(engine) == COUNTS
    with pytest.raises(NotEmptyError, match="--reset"):
        seed(engine)
    with Session(engine) as session:
        session.add(Country(name="Extra", iso2="ZZ", iso3="ZZZ"))
        session.commit()
    assert seed(engine, reset=True) == COUNTS
    with Session(engine) as session:
        assert session.scalar(select(Country).where(Country.iso2 == "ZZ")) is None


@pytest.mark.parametrize(
    ("model", "schema"),
    [(Country, CountryOut), (State, StateOut), (City, CityOut), (Language, LanguageOut)],
)
def test_all_seed_rows_satisfy_the_api_schemas(engine, model, schema):
    with Session(engine) as session:
        for row in session.scalars(select(model)):
            schema.model_validate(row)
