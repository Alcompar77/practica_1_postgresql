"""06_transactions.py

Goal:
- Demonstrate commit vs rollback.
- If an error occurs inside `with conn:`, psycopg rolls back automatically.

Run:
    python 06_transactions.py
"""

import psycopg

from common import dsn, load_config


def main() -> None:
    cfg = load_config()

    print("1) Demonstrating rollback on error...")

    try:
        with psycopg.connect(dsn(cfg)) as conn:
            with conn:  # transaction scope
                with conn.cursor() as cur:
                    # This insert is fine
                    cur.execute(
                        "INSERT INTO buyers (usr_id, usr_name, usr_location) VALUES (%s, %s, %s);",
                        (10, "Temporary User", "Bilbao"),
                    )

                    # Force an error: duplicate primary key (usr_id=10) in the same transaction
                    cur.execute(
                        "INSERT INTO buyers (usr_id, usr_name, usr_location) VALUES (%s, %s, %s);",
                        (10, "Duplicate User", "Bilbao"),
                    )

    except Exception as exc:
        print("Expected error happened:", type(exc).__name__)

    # Verify that the first insert was rolled back too
    with psycopg.connect(dsn(cfg)) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) FROM buyers WHERE usr_id = %s;", (10,))
            count = cur.fetchone()[0]

    print("Rows with usr_id=10 after rollback:", count)

    print("\n2) Demonstrating commit when no error occurs...")

    with psycopg.connect(dsn(cfg)) as conn:
        with conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO buyers (usr_id, usr_name, usr_location) VALUES (%s, %s, %s) "
                    "ON CONFLICT (usr_id) DO UPDATE SET usr_name = EXCLUDED.usr_name;",
                    (11, "Committed User", "Madrid"),
                )

    with psycopg.connect(dsn(cfg)) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT usr_id, usr_name FROM buyers WHERE usr_id = %s;", (11,))
            row = cur.fetchone()

    print("Committed row:", row)


if __name__ == "__main__":
    main()
