# This file is responsible for connecting to MongoDB
# and providing access to the collection used for search logs.

import os
from pymongo import MongoClient
from dotenv import load_dotenv


load_dotenv()

collection = None

mongo_uri = os.getenv("MONGO_URI")
mongo_db = os.getenv("MONGO_DB")
mongo_collection = os.getenv("MONGO_COLLECTION")

if mongo_uri and mongo_db and mongo_collection:
    try:
        client = MongoClient(mongo_uri)
        db = client[mongo_db]
        collection = db[mongo_collection]
    except Exception:
        pass


def get_collection():
    """
    Return the MongoDB collection used to store search logs.

    :return: MongoDB collection object if the connection is successful,
             otherwise None.
    """
    return collection