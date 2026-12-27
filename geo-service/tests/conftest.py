from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy.orm import sessionmaker

from geo_service.database import build_engine
from geo_service.dependencies import get_session
from geo_service.main import app
from scripts.seed import seed

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="session")
def make_database(tmp_path_factory):
    """Create a migrated, empty database; returns its engine and Alembic config."""

    def make():
        url = f"sqlite:///{tmp_path_factory.mktemp('db')}/test.db"
        config = Config(ROOT / "alembic.ini")
        config.attributes["database_url"] = url
        command.upgrade(config, "head")
        return build_engine(url), config

    return make


@pytest.fixture(scope="session")
def engine(make_database):
    engine, _ = make_database()
    seed(engine)
    return engine


@pytest.fixture
def client(engine):
    """A client whose commits are rolled back after each test."""
    with engine.connect() as connection:
        transaction = connection.begin()
        factory = sessionmaker(
            connection, expire_on_commit=False, join_transaction_mode="create_savepoint"
        )

        def override():
            with factory() as session:
                yield session

        app.dependency_overrides[get_session] = override
        yield TestClient(app)
        app.dependency_overrides.clear()
        transaction.rollback()


@pytest.fixture
def country(client):
    """Look up a country by its ISO 3166-1 alpha-2 code."""

    def get(iso2):
        return client.get("/countries", params={"iso2": iso2}).json()["items"][0]

    return get
