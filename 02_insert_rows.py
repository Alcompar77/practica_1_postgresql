"""02_insert_rows.py

Goal:
- Insert a few rows into buyers using safe query parameters.

Run:
    python 02_insert_rows.py
"""

import psycopg

from common import dsn, load_config


ROWS = [
    (1, "Ada Lovelace", "Madrid"),
    (2, "Grace Hopper", "Valencia"),
    (3, "Alan Turing", "Barcelona"),
]


def main() -> None:
    cfg = load_config()

    insert_sql = (
        "INSERT INTO buyers (usr_id, usr_name, usr_location) "
        "VALUES (%s, %s, %s) "
        "ON CONFLICT (usr_id) DO UPDATE SET "
        "usr_name = EXCLUDED.usr_name, "
        "usr_location = EXCLUDED.usr_location"
    )

    with psycopg.connect(dsn(cfg)) as conn:
        with conn:
            with conn.cursor() as cur:
                cur.executemany(insert_sql, ROWS)

    print(f"Inserted/Upserted {len(ROWS)} rows into buyers.")


if __name__ == "__main__":
    main()
