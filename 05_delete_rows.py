"""05_delete_rows.py

Goal:
- Delete a row safely using query parameters.

Run:
    python 05_delete_rows.py
"""

import psycopg

from common import dsn, load_config


def main() -> None:
    cfg = load_config()

    delete_sql = "DELETE FROM buyers WHERE usr_id = %s;"

    with psycopg.connect(dsn(cfg)) as conn:
        with conn:
            with conn.cursor() as cur:
                cur.execute(delete_sql, (3,))
                affected = cur.rowcount

    print(f"Deleted rows: {affected}")


if __name__ == "__main__":
    main()
