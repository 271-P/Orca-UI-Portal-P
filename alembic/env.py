from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context

# Import your settings and Base
from app.core.settings import settings
from app.db.base import Base  # This should import all models
from app import models  # Ensure models are imported so they register with Base

# Interpret the config file for Python logging.
config = context.config
fileConfig(config.config_file_name)

# Set the database URL dynamically from settings
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)

# Tell Alembic where to find your metadata
target_metadata = Base.metadata


def run_migrations_offline():
    """Run migrations in 'offline' mode."""
    context.configure(
        url=settings.DATABASE_URL,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Run migrations in 'online' mode."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
