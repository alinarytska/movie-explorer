# This file is responsible for formatting and printing
# user-friendly output in the console.

from datetime import datetime


def format_search_type(search_type):
    """
    Convert an internal search type value into user-friendly text.

    :param search_type: Internal search type value.
    :return: Readable text describing the search type.
    """
    search_type_map = {
        "keyword": "Search by keyword",
        "category_year": "Search by category and year"
    }
    return search_type_map.get(search_type, search_type)


def format_params(params):
    """
    Convert a dictionary of search parameters into readable text lines.

    :param params: Dictionary containing search parameters.
    :return: A list of formatted text lines.
    """
    lines = []

    if "keyword" in params:
        lines.append(f"Keyword: {params['keyword']}")

    if "category" in params:
        lines.append(f"Category: {params['category']}")

    if "year_from" in params and "year_to" in params:
        lines.append(f"Years: {params['year_from']} - {params['year_to']}")

    if not lines:
        lines.append("No parameters")

    return lines


def format_timestamp(timestamp):
    """
    Convert an ISO timestamp into a shorter readable format.

    :param timestamp: Timestamp string in ISO format.
    :return: Formatted timestamp string.
    """
    try:
        dt = datetime.fromisoformat(timestamp)
        return dt.strftime("%Y-%m-%d | %H:%M:%S")
    except (ValueError, TypeError):
        return str(timestamp)


def print_separator():
    """
    Print a visual separator line in the console.

    :return: None
    """
    print("=" * 50)


def print_section_title(title, emoji="🎬"):
    """
    Print a formatted section title with an optional emoji.

    :param title: Title text to display.
    :param emoji: Emoji to display before the title.
                  Default is '🎬'.
    :return: None
    """
    print(f"\n{emoji} {title}")
    print("=" * 50)


def print_info(message):
    """
    Print an informational message.

    :param message: Message text to display.
    :return: None
    """
    print(f"\nℹ️ {message}")


def print_success(message):
    """
    Print a success message.

    :param message: Message text to display.
    :return: None
    """
    print(f"\n✅ {message}")


def print_warning(message):
    """
    Print a warning message.

    :param message: Message text to display.
    :return: None
    """
    print(f"\n⚠️ {message}")


def print_end_of_results():
    """
    Print a message indicating that all results have been displayed.

    :return: None
    """
    print("\n🏁 End of results.")


def print_movies(movies, start_number):
    """
    Print one page of movies in a numbered list.

    :param movies: List of movie dictionaries.
    :param start_number: Starting number for movie numbering.
    :return: None
    """
    print_separator()

    for i, movie in enumerate(movies, start=start_number):
        print(f"{i}. {movie['title']} ({movie['release_year']})")

    print_separator()


def print_top_queries(queries):
    """
    Print a list of the most popular search queries.

    :param queries: List of query documents from MongoDB.
    :return: None
    """
    if not queries:
        print_warning("No statistics available yet.")
        return

    print_section_title("Most Popular Queries", "📊")

    for i, query in enumerate(queries, start=1):
        search_type = format_search_type(query["search_type"])
        params = query["params"]
        count = query["search_count"]
        timestamp = query["timestamp"]

        print(f"{i}. {search_type}")

        for line in format_params(params):
            print(f"   • {line}")

        print(f"   • Times used: {count}")
        print(f"   • Last search: {format_timestamp(timestamp)}")
        print("-" * 50)


def print_last_queries(queries):
    """
    Print a list of the most recent search queries.

    :param queries: List of query documents from MongoDB.
    :return: None
    """
    if not queries:
        print_warning("No statistics available yet.")
        return

    print_section_title("Last Unique Queries", "🕒")

    for i, query in enumerate(queries, start=1):
        search_type = format_search_type(query["search_type"])
        params = query["params"]
        timestamp = query["timestamp"]

        print(f"{i}. {search_type}")

        for line in format_params(params):
            print(f"   • {line}")

        print(f"   • Time: {format_timestamp(timestamp)}")
        print("-" * 50)