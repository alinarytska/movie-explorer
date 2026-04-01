# This file is responsible for collecting search statistics
# from MongoDB for the statistics menu.

from database.mongo_connector import get_collection
from database.db_output_messages import print_db_error, print_collection_not_available


def get_top_queries(limit=5):
    """
    Retrieve the most frequently used search queries from MongoDB.
    Queries are sorted by search_count in descending order.

    :param limit: Maximum number of queries to return.
                  Default is 5.
    :return: A list of the most popular search queries.
    """
    collection = get_collection()

    if collection is None:
        print_collection_not_available()
        return []

    try:
        pipeline = [
            {"$sort": {"search_count": -1}},
            {"$limit": limit}
        ]

        return list(collection.aggregate(pipeline))

    except Exception:
        print_db_error()
        return []


def get_last_queries(limit=5):
    """
    Retrieve the most recent search queries from MongoDB.
    Queries are sorted by timestamp in descending order.

    :param limit: Maximum number of queries to return.
    :return: A list of the most recent search queries.
    """
    collection = get_collection()

    if collection is None:
        print_collection_not_available()
        return []

    try:
        pipeline = [
            {"$sort": {"timestamp": -1}},
            {"$limit": limit}
        ]

        return list(collection.aggregate(pipeline))

    except Exception:
        print_db_error()
        return []