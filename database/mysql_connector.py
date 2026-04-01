# This file is responsible for connecting to MySQL
# and executing SQL queries for the application.

import os
import pymysql
from pymysql.cursors import DictCursor
from database.db_output_messages import print_db_error
from dotenv import load_dotenv


load_dotenv()

config = {
    "host": os.getenv("MYSQL_HOST"),
    "port": int(os.getenv("MYSQL_PORT", 3306)),
    "user": os.getenv("MYSQL_USER"),
    "password": os.getenv("MYSQL_PASSWORD"),
    "database": os.getenv("MYSQL_DB"),
}


def execute_query(query, params=None, fetch_all=True):
    """
    Execute an SQL query and return the result.

    :param query: SQL query string to execute.
    :param params: Tuple or list of parameters for the SQL query.
                   Default is None.
    :param fetch_all: If True, return all rows.
                      If False, return only one row.
                      Default is True.
    :return: A list of dictionary rows, one dictionary row,
             an empty list, or None depending on the query result.
    """
    try:
        with pymysql.connect(**config, cursorclass=DictCursor) as connection:
            with connection.cursor() as cursor:
                cursor.execute(query, params)

                if fetch_all:
                    return cursor.fetchall()

                return cursor.fetchone()

    except pymysql.MySQLError:
        print_db_error()
        return [] if fetch_all else None