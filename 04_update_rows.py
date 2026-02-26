"""04_update_rows.py

Goal:
- Update a row (change location for a specific user).

Run:
    python 04_update_rows.py
"""

import psycopg

from common import dsn, load_config


def main() -> None:
    cfg = load_config()

    update_sql = "UPDATE buyers SET usr_location = %s WHERE usr_id = %s;"

    with psycopg.connect(dsn(cfg)) as conn:
        with conn:
            with conn.cursor() as cur:
                cur.execute(update_sql, ("Sevilla", 1))
                affected = cur.rowcount

    print(f"Updated rows: {affected}")


if __name__ == "__main__":
    main()
