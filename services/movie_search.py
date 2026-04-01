# This file is responsible for searching movies in the MySQL database
# by keyword, category, and year range.

from database.mysql_connector import execute_query


def search_by_keyword(keyword, limit=10, offset=0):
    """
    Search movies by keyword in the title with pagination.

    :param keyword: Keyword to search for in movie titles.
    :param limit: Maximum number of movies to return.
                  Default is 10.
    :param offset: Number of movies to skip before returning results.
                   Default is 0.
    :return: A list of movies matching the keyword.
    """
    query = """
        SELECT title, release_year
        FROM film
        WHERE title LIKE %s
        ORDER BY title
        LIMIT %s OFFSET %s
    """

    return execute_query(query, (f"%{keyword}%", limit, offset))


def count_movies_by_keyword(keyword):
    """
    Count how many movies match the given keyword.

    :param keyword: Keyword to search for in movie titles.
    :return: Total number of matching movies,
             or None if a database error occurs.
    """
    query = """
        SELECT COUNT(*) AS movies_count
        FROM film
        WHERE title LIKE %s
    """

    result = execute_query(query, (f"%{keyword}%",), fetch_all=False)

    if result is None:
        return None

    return result["movies_count"]


def get_all_categories():
    """
    Retrieve all movie categories from the database.

    :return: A list of category names sorted alphabetically.
    """
    query = """
        SELECT name
        FROM category
        ORDER BY name
    """

    categories = execute_query(query)
    return [row["name"] for row in categories]


def get_year_range():
    """
    Retrieve the minimum and maximum release year from the database.

    :return: A dictionary with keys 'min_year' and 'max_year'.
             If no data is available, both values are None.
    """
    query = """
        SELECT
            MIN(release_year) AS min_year,
            MAX(release_year) AS max_year
        FROM film
    """

    result = execute_query(query, fetch_all=False)

    if result:
        return {
            "min_year": result["min_year"],
            "max_year": result["max_year"]
        }

    return {
        "min_year": None,
        "max_year": None
    }


def search_by_category_and_years(category, year_from, year_to, limit=10, offset=0):
    """
    Search movies by category and release year range with pagination.

    :param category: Selected movie category.
    :param year_from: Start year of the range.
    :param year_to: End year of the range.
    :param limit: Maximum number of movies to return.
                  Default is 10.
    :param offset: Number of movies to skip before returning results.
                   Default is 0.
    :return: A list of movies matching the category and year range.
    """
    query = """
        SELECT f.title, f.release_year
        FROM film f
        JOIN film_category fc ON f.film_id = fc.film_id
        JOIN category c ON fc.category_id = c.category_id
        WHERE c.name = %s
          AND f.release_year BETWEEN %s AND %s
        ORDER BY f.title
        LIMIT %s OFFSET %s
    """

    return execute_query(
        query,
        (category, year_from, year_to, limit, offset)
    )


def count_movies_by_category_and_years(category, year_from, year_to):
    """
    Count how many movies match the selected category and year range.

    :param category: Selected movie category.
    :param year_from: Start year of the range.
    :param year_to: End year of the range.
    :return: Total number of matching movies,
             or None if a database error occurs.
    """
    query = """
        SELECT COUNT(*) AS movies_count
        FROM film f
        JOIN film_category fc ON f.film_id = fc.film_id
        JOIN category c ON fc.category_id = c.category_id
        WHERE c.name = %s
          AND f.release_year BETWEEN %s AND %s
    """

    result = execute_query(
        query,
        (category, year_from, year_to),
        fetch_all=False
    )

    if result is None:
        return None

    return result["movies_count"]