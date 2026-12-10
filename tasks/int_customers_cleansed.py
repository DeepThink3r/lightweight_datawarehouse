import sys
from pathlib import Path

root_dir = Path.cwd().parent 
if str(root_dir) not in sys.path:
    sys.path.append(str(root_dir))

import polars as pl
from utils.connections import get_postgres_connection
from adbc_driver_postgresql import dbapi

def transform_customers_cleansed() -> None:

    uri_connection_pgsql = get_postgres_connection()

    tb_truncate = "TRUNCATE TABLE intermediate.customers_cleansed"

    tb_insert = """
        INSERT INTO intermediate.customers_cleansed (
            customerid,
            companyname,
            country,
            city
        )
        SELECT
            customerid,
            companyname,
            country,
            city
        from staging.northwind_customers
    """

    with dbapi.connect(uri_connection_pgsql) as conn:
        with conn.cursor() as cur:

            cur.execute(tb_truncate)
            cur.execute(tb_insert)

        conn.commit()

if __name__ == '__main__':
    transform_customers_cleansed()