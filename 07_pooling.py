"""07_pooling.py

Goal:
- Use a simple connection pool.
- This is useful for applications that open many short-lived connections.

Run:
    python 07_pooling.py
"""

from psycopg_pool import ConnectionPool

from common import dsn, load_config


def main() -> None:
    cfg = load_config()

    # Open the pool (min_size/max_size can be tuned)
    pool = ConnectionPool(conninfo=dsn(cfg), min_size=1, max_size=4, open=True)

    try:
        # Get a pooled connection and run a query
        with pool.connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT COUNT(*) FROM buyers;")
                count = cur.fetchone()[0]

        print("buyers count (via pool):", count)
    finally:
        pool.close()


if __name__ == "__main__":
    main()
