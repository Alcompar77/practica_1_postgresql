"""Shared helpers for the examples.

- Loads environment variables from .env (if present)
- Builds a psycopg connection string
"""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class PgConfig:
    host: str
    port: int
    dbname: str
    user: str
    password: str


def load_config() -> PgConfig:
    # Load .env if it exists (safe to call even if not present)
    load_dotenv()

    host = os.getenv("PGHOST", "127.0.0.1")
    port = int(os.getenv("PGPORT", "5432"))
    dbname = os.getenv("PGDATABASE", "postgres")
    user = os.getenv("PGUSER", "postgres")
    password = os.getenv("PGPASSWORD", "")

    if not password:
        raise RuntimeError(
            "PGPASSWORD is empty. Copy .env.example to .env and set credentials."
        )

    return PgConfig(host=host, port=port, dbname=dbname, user=user, password=password)


def dsn(cfg: PgConfig) -> str:
    # DSN format: "host=... port=... dbname=... user=... password=..."
    return (
        f"host={cfg.host} "
        f"port={cfg.port} "
        f"dbname={cfg.dbname} "
        f"user={cfg.user} "
        f"password={cfg.password}"
    )
