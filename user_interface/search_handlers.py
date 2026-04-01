# This file is responsible for running movie searches,
# logging and displaying paginated results.

from services.movie_search import (
    search_by_keyword,
    count_movies_by_keyword,
    get_all_categories,
    get_year_range,
    search_by_category_and_years,
    count_movies_by_category_and_years
)

from user_interface.user_input import (
    input_keyword,
    confirm_action,
    choose_category,
    input_year_range
)

from services.search_logs import log_search

from user_interface.formatter import (
    print_movies,
    print_info,
    print_success,
    print_warning,
    print_end_of_results
)


PAGE_SIZE = 10


def show_search_results(total_movies, fetch_function, *args):
    """
    Display search results page by page using LIMIT and OFFSET pagination.

    :param total_movies: Total number of movies found.
    :param fetch_function: Function used to fetch one page of results.
    :param args: Additional arguments required by the fetch function.
    :return: None
    """
    print_success(f"Found {total_movies} movies.")

    offset = 0
    total_pages = (total_movies + PAGE_SIZE - 1) // PAGE_SIZE

    while offset < total_movies:
        movies = fetch_function(*args, PAGE_SIZE, offset)

        if not movies:
            print_warning("Failed to load movies. Please try again.")
            return

        current_page = (offset // PAGE_SIZE) + 1
        print_info(f"Page {current_page} of {total_pages}")

        print_movies(movies, offset + 1)
        offset += PAGE_SIZE

        if offset < total_movies:
            if not confirm_action(f"\nShow next {PAGE_SIZE} movies? (y/n): "):
                return
        else:
            print_end_of_results()


def handle_keyword_search():
    """
    Handle repeated keyword search flow.

    The function:
    - requests a keyword from the user,
    - retrieves total results,
    - logs the search if the query is processed successfully,
    - displays paginated results.

    :return: None
    """
    while True:
        keyword = input_keyword()

        if keyword is None:
            return

        total_movies = count_movies_by_keyword(keyword)

        if total_movies is None:
            return

        log_search("keyword", {"keyword": keyword})

        if total_movies == 0:
            print_warning("No movies matched your search.")
            continue

        show_search_results(total_movies, search_by_keyword, keyword)


def handle_category_year_search():
    """
    Handle the full workflow of searching movies by category and year range.

    The function:
    - loads categories and year range,
    - allows the user to select a category,
    - asks for a year range,
    - logs the search if the query is processed successfully,
    - displays paginated results.

    :return: None
    """
    categories = get_all_categories()
    year_range = get_year_range()

    if not categories:
        print_warning("Could not load categories.")
        return

    if year_range["min_year"] is None or year_range["max_year"] is None:
        print_warning("Could not load year range.")
        return

    while True:
        category = choose_category(categories)
        if category is None:
            return

        year_from, year_to = input_year_range(
            year_range["min_year"],
            year_range["max_year"]
        )

        if year_from is None:
            return

        process_category_year_search(category, year_from, year_to)

        if confirm_action("\nSearch again? (y/n): "):
            continue
        return


def process_category_year_search(category, year_from, year_to):
    """
    Execute a category and year range search and display results.

    The function:
    - counts total matching movies,
    - logs the search if the query is processed successfully,
    - displays results with pagination.

    :param category: Selected movie category.
    :param year_from: Start year.
    :param year_to: End year.
    :return: None
    """
    total_movies = count_movies_by_category_and_years(
        category,
        year_from,
        year_to
    )

    if total_movies is None:
        return

    log_search(
        "category_year",
        {"category": category, "year_from": year_from, "year_to": year_to}
    )

    if total_movies == 0:
        print_warning("No movies matched your search.")
        return

    show_search_results(
        total_movies,
        search_by_category_and_years,
        category,
        year_from,
        year_to
    )