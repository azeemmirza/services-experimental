"""Load the JSON files in seed/ into the database.

Run `uv run alembic upgrade head` first to create the tables.

uv run python -m scripts.seed               # fill an empty database
uv run python -m scripts.seed --if-empty    # same, but do nothing if it already has data
uv run python -m scripts.seed --reset       # delete all data, then load it again
"""

import argparse
import json
import sys
from itertools import batched
from pathlib import Path

from sqlalchemy import Engine, insert, inspect, select

from geo_service.api.cities.models import City
from geo_service.api.countries.models import Country, CountryLanguage
from geo_service.api.languages.models import Language
from geo_service.api.states.models import State
from geo_service.database import Base, engine

SEED_DIR = Path(__file__).resolve().parent.parent / "seed"
BATCH_SIZE = 5000

# Each model loads from seed/<table name>.json, whose keys are the model's columns.
# Parents come before children so that foreign keys resolve.
MODELS: list[type[Base]] = [Language, Country, CountryLanguage, State, City]


class SeedError(Exception):
    pass


class NotEmptyError(SeedError):
    pass


def seed(engine: Engine, seed_dir: Path = SEED_DIR, reset: bool = False) -> dict[str, int]:
    """Load every seed file in one transaction and return the row count per table."""
    if not inspect(engine).has_table(Country.__tablename__):
        raise SeedError("Tables are missing; run `uv run alembic upgrade head` first")

    counts = {}
    with engine.begin() as connection:
        if reset:
            for model in reversed(MODELS):
                connection.execute(model.__table__.delete())
        elif any(connection.execute(select(model.__table__).limit(1)).first() for model in MODELS):
            raise NotEmptyError("Database already has data; use --reset to delete and reload it")

        for model in MODELS:
            table = model.__tablename__
            rows = json.loads((seed_dir / f"{table}.json").read_text(encoding="utf-8"))
            for batch in batched(rows, BATCH_SIZE):
                connection.execute(insert(model), list(batch))
            counts[table] = len(rows)
    return counts


def main() -> None:
    parser = argparse.ArgumentParser(description="Load the seed files into the database")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--if-empty", action="store_true", help="do nothing if the database already has data"
    )
    mode.add_argument(
        "--reset", action="store_true", help="delete ALL existing data (including edits) first"
    )
    args = parser.parse_args()
    try:
        counts = seed(engine, reset=args.reset)
    except NotEmptyError as error:
        if args.if_empty:
            print("Database already has data; nothing to do")
            return
        sys.exit(str(error))
    except SeedError as error:
        sys.exit(str(error))
    for table, count in counts.items():
        print(f"{table}: {count}")


if __name__ == "__main__":
    main()
