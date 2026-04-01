# This file is responsible for saving search history to MongoDB.

from datetime import datetime
from database.mongo_connector import get_collection
from database.db_output_messages import print_db_error, print_collection_not_available


def log_search(search_type, params):
    """
    Save or update a search log in MongoDB.
    If a document with the same search_type and params already exists,
    its search_count is incremented and timestamp is updated.
    Otherwise, a new document is created.

    :param search_type: Type of search (e.g. 'keyword', 'category_year').
    :param params: Dictionary containing search parameters.
    :return: None
    """
    collection = get_collection()

    if collection is None:
        print_collection_not_available()
        return

    try:
        collection.update_one(
            {
                "search_type": search_type,
                "params": params
            },
            {
                "$set": {
                    "timestamp": datetime.now().replace(microsecond=0).isoformat()
                },
                "$inc": {
                    "search_count": 1
                }
            },
            upsert=True
        )

    except Exception:
        print_db_error()