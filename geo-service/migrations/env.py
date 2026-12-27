from alembic import context

# Importing the models registers their tables on Base.metadata.
import geo_service.api.cities.models
import geo_service.api.countries.models
import geo_service.api.languages.models
import geo_service.api.states.models  # noqa: F401
from geo_service.config import settings
from geo_service.database import Base, build_engine

# Tests point Alembic at their own database through this attribute.
url = context.config.attributes.get("database_url", settings.database_url)

# SQLite cannot alter most things in place, so batch mode rebuilds the table instead.
options = {"target_metadata": Base.metadata, "render_as_batch": True}

if context.is_offline_mode():
    context.configure(url=url, literal_binds=True, **options)
    with context.begin_transaction():
        context.run_migrations()
else:
    engine = build_engine(url)
    with engine.connect() as connection:
        context.configure(connection=connection, **options)
        with context.begin_transaction():
            context.run_migrations()
    engine.dispose()
