"""03_select_rows.py

Goal:
- Select rows and print them.

Run:
    python 03_select_rows.py
"""

import psycopg

from common import dsn, load_config


def main() -> None:
    cfg = load_config()

    select_sql = (
        "SELECT usr_id, usr_name, usr_location, created_at "
        "FROM buyers "
        "ORDER BY usr_id"
    )

    with psycopg.connect(dsn(cfg)) as conn:
        with conn.cursor() as cur:
            cur.execute(select_sql)
            rows = cur.fetchall()

    print("buyers rows:")
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
