import sys
from pathlib import Path

root_dir = Path.cwd().parent 
if str(root_dir) not in sys.path:
    sys.path.append(str(root_dir))

import polars as pl
from utils.connections import get_postgres_connection
from adbc_driver_postgresql import dbapi

def transform_salesman_cleansed() -> None:

    uri_connection_pgsql = get_postgres_connection()

    tb_truncate = "TRUNCATE TABLE intermediate.salesman_cleansed;"

    tb_insert = """
        INSERT INTO intermediate.salesman_cleansed (
            employeeid,
            name,
            title
        )
        SELECT
            employeeid,
            firstname || ' ' || lastname AS name,
            title
        FROM staging.northwind_employees;
    """

    with dbapi.connect(uri_connection_pgsql) as conn:
        with conn.cursor() as cur:

            cur.execute(tb_truncate)

            cur.execute(tb_insert)

        conn.commit()

if __name__ == '__main__':
    transform_salesman_cleansed()