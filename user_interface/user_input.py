# This file is responsible for handling user input
# and validating input values in the console interface.

from user_interface.formatter import (
    print_warning,
    print_success,
    print_section_title,
    print_separator
)


MAX_KEYWORD_LENGTH = 80


def input_keyword():
    """
    Ask the user to enter a keyword for movie search.

    The user can enter 0 to return to the previous menu.

    :return: Entered keyword as a string, or None if the user goes back.
    """
    while True:
        keyword = input("\nEnter keyword (or 0 to go back): ").strip().lower()

        if keyword == "0":
            return None

        if not keyword:
            print_warning("Keyword cannot be empty.")
            continue

        if len(keyword) > MAX_KEYWORD_LENGTH:
            print_warning(f"Keyword is too long. Please use no more than {MAX_KEYWORD_LENGTH} characters.")
            continue

        return keyword


def confirm_action(message):
    """
    Ask the user to confirm an action (y/n).

    :param message: Question text to display.
    :return: True if 'y', False if 'n'.
    """
    while True:
        user_input = input(message).strip().lower()

        if user_input == "y":
            return True

        if user_input == "n":
            return False

        print_warning("Invalid input. Please enter y or n.")


def choose_category(categories):
    """
    Display available categories and let the user choose one.

    The user selects a category by entering its number.
    The user can enter 0 to return to the previous menu.

    :param categories: List of available category names.
    :return: Selected category name, or None if the user goes back.
    """
    print_section_title("Available Categories", "🎞️")

    for i, category in enumerate(categories, start=1):
        print(f"{i}. {category}")

    print_separator()

    while True:
        user_input = input("\nEnter category number (0 to go back): ").strip()

        if not user_input.isdigit():
            print_warning("Invalid input. Please enter a number.")
            continue

        choice = int(user_input)

        if choice == 0:
            return None

        if 1 <= choice <= len(categories):
            selected_category = categories[choice - 1]
            print_success(f"Selected category: {selected_category}")
            return selected_category

        print_warning("Invalid category number. Please choose a number from the list.")


def input_year_range(min_year, max_year):
    """
    Ask the user to enter a release year range.
    The user can press Enter to skip a field and use the minimum
    or maximum available year. The user can enter 0 to go back.

    :param min_year: Minimum available release year.
    :param max_year: Maximum available release year.
    :return: A tuple (year_from, year_to), or (None, None) if the user goes back.
    """
    print_section_title("Year Range", "📅")
    print(f"Available year range: {min_year} - {max_year}")
    print("Press Enter to skip any field or 0 to go back.")

    while True:
        year_from_input = input("\nEnter start year: ").strip()

        if year_from_input == "0":
            return None, None

        if year_from_input and not year_from_input.isdigit():
            print_warning("Please enter a number for the start year.")
            continue

        year_to_input = input("Enter end year: ").strip()

        if year_to_input == "0":
            return None, None

        if year_to_input and not year_to_input.isdigit():
            print_warning("Please enter a number for the end year.")
            continue

        year_from = int(year_from_input) if year_from_input else min_year
        year_to = int(year_to_input) if year_to_input else max_year

        if year_from > year_to:
            print_warning("Start year cannot be greater than end year.")
            continue

        if year_from < min_year or year_to > max_year:
            print_warning(f"Please enter years between {min_year} and {max_year}.")
            continue

        return year_from, year_to
