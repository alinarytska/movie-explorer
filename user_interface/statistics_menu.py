# This file is responsible for displaying the statistics submenu
# and handling user interaction with search statistics.

from services.statistics_service import (
    get_top_queries,
    get_last_queries
)
from user_interface.formatter import (
    print_top_queries,
    print_last_queries,
    print_section_title,
    print_warning,
    print_separator
)


def show_statistics_menu():
    """
    Display the statistics submenu.

    :return: None
    """
    print_section_title("Search Statistics Menu", "📊")

    print("1. Show Top 5 most popular queries")
    print("2. Show Last 5 unique queries")
    print("0. Back to main menu")

    print_separator()


def handle_statistics_menu():
    """
    Handle user interaction with the statistics submenu.

    The function keeps showing the statistics menu until
    the user chooses to return to the main menu.

    :return: None
    """
    while True:
        show_statistics_menu()
        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            queries = get_top_queries()
            print_top_queries(queries)

        elif choice == "2":
            queries = get_last_queries()
            print_last_queries(queries)

        elif choice == "0":
            break

        else:
            print_warning("Invalid option. Please choose one of the menu numbers.")