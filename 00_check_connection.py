"""00_check_connection.py

Goal:
- Connect to PostgreSQL
- Print a couple of basic server details

Run:
    python 00_check_connection.py
"""

import psycopg

from common import dsn, load_config


def main() -> None:
    cfg = load_config()

    # Open a connection. In psycopg v3 this is a DB-API 2.0 style connection.
    with psycopg.connect(dsn(cfg)) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT version(), current_database(), current_user;")
            version, dbname, user = cur.fetchone()

    print("Connected successfully!")
    print("Database:", dbname)
    print("User:", user)
    print("Server version:", version)


if __name__ == "__main__":
    main()
