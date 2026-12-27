"""initial schema

Revision ID: 0001
Revises:
Create Date: 2026-12-27 11:39:35.370262
"""

import sqlalchemy as sa
from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "countries",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("iso2", sa.String(), nullable=False),
        sa.Column("iso3", sa.String(), nullable=False),
        sa.Column("numeric_code", sa.String(), nullable=True),
        sa.Column("phone_code", sa.String(), nullable=True),
        sa.Column("capital", sa.String(), nullable=True),
        sa.Column("currency", sa.String(), nullable=True),
        sa.Column("currency_name", sa.String(), nullable=True),
        sa.Column("currency_symbol", sa.String(), nullable=True),
        sa.Column("tld", sa.String(), nullable=True),
        sa.Column("native_name", sa.String(), nullable=True),
        sa.Column("nationality", sa.String(), nullable=True),
        sa.Column("region", sa.String(), nullable=True),
        sa.Column("subregion", sa.String(), nullable=True),
        sa.Column("population", sa.Integer(), nullable=True),
        sa.Column("area_sq_km", sa.Double(), nullable=True),
        sa.Column("latitude", sa.Double(), nullable=True),
        sa.Column("longitude", sa.Double(), nullable=True),
        sa.Column("emoji", sa.String(), nullable=True),
        sa.Column("wikidata_id", sa.String(), nullable=True),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_countries")),
        sa.UniqueConstraint("iso2", name=op.f("uq_countries_iso2")),
        sa.UniqueConstraint("iso3", name=op.f("uq_countries_iso3")),
    )
    with op.batch_alter_table("countries", schema=None) as batch_op:
        batch_op.create_index(batch_op.f("ix_countries_name"), ["name"], unique=False)
        batch_op.create_index(batch_op.f("ix_countries_region"), ["region"], unique=False)

    op.create_table(
        "languages",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("code", sa.String(), nullable=False),
        sa.Column("name", sa.String(), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_languages")),
        sa.UniqueConstraint("code", name=op.f("uq_languages_code")),
    )
    with op.batch_alter_table("languages", schema=None) as batch_op:
        batch_op.create_index(batch_op.f("ix_languages_name"), ["name"], unique=False)

    op.create_table(
        "country_languages",
        sa.Column("country_id", sa.Integer(), nullable=False),
        sa.Column("language_id", sa.Integer(), nullable=False),
        sa.Column("population_percent", sa.Double(), nullable=True),
        sa.Column("official_status", sa.String(), nullable=True),
        sa.ForeignKeyConstraint(
            ["country_id"], ["countries.id"], name=op.f("fk_country_languages_country_id_countries")
        ),
        sa.ForeignKeyConstraint(
            ["language_id"],
            ["languages.id"],
            name=op.f("fk_country_languages_language_id_languages"),
        ),
        sa.PrimaryKeyConstraint("country_id", "language_id", name=op.f("pk_country_languages")),
    )
    with op.batch_alter_table("country_languages", schema=None) as batch_op:
        batch_op.create_index(
            batch_op.f("ix_country_languages_language_id"), ["language_id"], unique=False
        )

    op.create_table(
        "states",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("country_id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("code", sa.String(), nullable=True),
        sa.Column("iso3166_2", sa.String(), nullable=True),
        sa.Column("type", sa.String(), nullable=True),
        sa.Column("native_name", sa.String(), nullable=True),
        sa.Column("population", sa.Integer(), nullable=True),
        sa.Column("latitude", sa.Double(), nullable=True),
        sa.Column("longitude", sa.Double(), nullable=True),
        sa.Column("timezone", sa.String(), nullable=True),
        sa.Column("wikidata_id", sa.String(), nullable=True),
        sa.ForeignKeyConstraint(
            ["country_id"], ["countries.id"], name=op.f("fk_states_country_id_countries")
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_states")),
        sa.UniqueConstraint("country_id", "code", name=op.f("uq_states_country_id_code")),
    )
    with op.batch_alter_table("states", schema=None) as batch_op:
        batch_op.create_index(
            batch_op.f("ix_states_country_id_name"), ["country_id", "name"], unique=False
        )
        batch_op.create_index(batch_op.f("ix_states_name"), ["name"], unique=False)

    op.create_table(
        "cities",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("country_id", sa.Integer(), nullable=False),
        sa.Column("state_id", sa.Integer(), nullable=True),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("type", sa.String(), nullable=True),
        sa.Column("native_name", sa.String(), nullable=True),
        sa.Column("population", sa.Integer(), nullable=True),
        sa.Column("latitude", sa.Double(), nullable=True),
        sa.Column("longitude", sa.Double(), nullable=True),
        sa.Column("timezone", sa.String(), nullable=True),
        sa.Column("wikidata_id", sa.String(), nullable=True),
        sa.ForeignKeyConstraint(
            ["country_id"], ["countries.id"], name=op.f("fk_cities_country_id_countries")
        ),
        sa.ForeignKeyConstraint(
            ["state_id"], ["states.id"], name=op.f("fk_cities_state_id_states")
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_cities")),
    )
    with op.batch_alter_table("cities", schema=None) as batch_op:
        batch_op.create_index(
            batch_op.f("ix_cities_country_id_name"), ["country_id", "name"], unique=False
        )
        batch_op.create_index(batch_op.f("ix_cities_name"), ["name"], unique=False)
        batch_op.create_index(
            batch_op.f("ix_cities_state_id_name"), ["state_id", "name"], unique=False
        )


def downgrade() -> None:
    with op.batch_alter_table("cities", schema=None) as batch_op:
        batch_op.drop_index(batch_op.f("ix_cities_state_id_name"))
        batch_op.drop_index(batch_op.f("ix_cities_name"))
        batch_op.drop_index(batch_op.f("ix_cities_country_id_name"))

    op.drop_table("cities")
    with op.batch_alter_table("states", schema=None) as batch_op:
        batch_op.drop_index(batch_op.f("ix_states_name"))
        batch_op.drop_index(batch_op.f("ix_states_country_id_name"))

    op.drop_table("states")
    with op.batch_alter_table("country_languages", schema=None) as batch_op:
        batch_op.drop_index(batch_op.f("ix_country_languages_language_id"))

    op.drop_table("country_languages")
    with op.batch_alter_table("languages", schema=None) as batch_op:
        batch_op.drop_index(batch_op.f("ix_languages_name"))

    op.drop_table("languages")
    with op.batch_alter_table("countries", schema=None) as batch_op:
        batch_op.drop_index(batch_op.f("ix_countries_region"))
        batch_op.drop_index(batch_op.f("ix_countries_name"))

    op.drop_table("countries")
