import os
import sys
from logging.config import fileConfig
from sqlalchemy import create_engine
from sqlalchemy.pool import NullPool
from alembic import context

# Make sure project root is on sys.path
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# Optional: load .env
from dotenv import load_dotenv
load_dotenv()

from utils.db_connecton import Base  
from model import models  # import models so metadata is populated

# this is the Alembic Config object
config = context.config
fileConfig(config.config_file_name)

# Use env var or fallback to alembic.ini value
DB_URL = (
    os.getenv("DATABASE_URL")
    or config.get_main_option("sqlalchemy.url")
)

if not DB_URL:
    raise RuntimeError("DATABASE_URL not set and sqlalchemy.url missing in alembic.ini")

target_metadata = Base.metadata

def run_migrations_offline():
    context.configure(
        url=DB_URL,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    engine = create_engine(DB_URL, pool_pre_ping=True, poolclass=NullPool)
    with engine.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()

