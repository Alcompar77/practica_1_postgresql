"""01_create_schema.py

Goal:
- Create the demo table and constraints.

Run:
    python 01_create_schema.py
"""

from pathlib import Path

import psycopg

from common import dsn, load_config


def main() -> None:
    cfg = load_config()
    sql = Path("sql/01_schema.sql").read_text(encoding="utf-8")

    with psycopg.connect(dsn(cfg)) as conn:
        # Using `with conn:` automatically commits if no exception happens,
        # or rolls back if an exception is raised.
        with conn:
            with conn.cursor() as cur:
                cur.execute(sql)

    print("Schema created/verified (buyers table).")


if __name__ == "__main__":
    main()
