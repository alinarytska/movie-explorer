# This file is responsible for displaying the main menu
# and controlling navigation through the application.

from user_interface.search_handlers import (
    handle_keyword_search,
    handle_category_year_search
)
from user_interface.statistics_menu import handle_statistics_menu
from user_interface.formatter import print_section_title, print_warning, print_separator


def show_main_menu():
    """
    Display the main menu of the application.

    :return: None
    """
    print_section_title("Movie Explorer Menu", "🎬")

    print("1. Search movies by keyword")
    print("2. Search movies by category and year range")
    print("3. View search statistics")
    print("0. Exit")

    print_separator()


def main_menu():
    """
    Run the main application loop and handle user navigation.

    The function keeps showing the main menu until the user
    chooses to exit the program.

    :return: None
    """
    while True:
        show_main_menu()
        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            handle_keyword_search()
        elif choice == "2":
            handle_category_year_search()
        elif choice == "3":
            handle_statistics_menu()
        elif choice == "0":
            print("\n👋 Goodbye!")
            break
        else:
            print_warning("Invalid option. Please choose one of the menu numbers.")