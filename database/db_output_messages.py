# This file contains reusable database-related error messages.
# It is used to avoid duplication and to keep database modules
# independent from the user interface layer.


def print_db_error():
    """
    Print a general database error message.
    """
    print("\n❌ Database error. Please try again later.")


def print_collection_not_available():
    """
    Print message when MongoDB collection is not available.
    """
    print("\n❌ Search history is currently unavailable. Please check the database connection.")