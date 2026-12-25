import os
import sys
import time

import psycopg


def main() -> None:
    conninfo = {
        'dbname': os.environ['POSTGRES_DB'],
        'user': os.environ['POSTGRES_USER'],
        'password': os.environ['POSTGRES_PASSWORD'],
        'host': os.environ.get('SQL_HOST', 'theatre-db'),
        'port': os.environ.get('SQL_PORT', '5432'),
    }
    deadline = time.time() + 60
    last_error = None
    while time.time() < deadline:
        try:
            with psycopg.connect(**conninfo):
                return
        except psycopg.Error as exc:
            last_error = exc
            time.sleep(1)
    print(f'PostgreSQL is not ready: {last_error}', file=sys.stderr)
    sys.exit(1)


if __name__ == '__main__':
    main()
