"""
Python Program Menu Selector

This program allows a user to select an option from the menu, then
generates a result.

Author: Spencer Renfro
Date: 2026-01-22
"""
from my_modules import option_1_module, option_2_module, option_3_module, option_4_module


def print_welcome_message():
    """
    Prints welcome message for the user
    """
    print("""
    Welcome to the Python State Information Program\n
    Please select a valid option from the menu below\n
    """)


def print_menu():
    """
     Prompts the user for input and returns the input.
     """
    menu_user_input = input("""
\t1. Display all U.S. States in Alphabetical order along with the
\tCapital, State Population, and Flower\n
\t2. Search for a specific state and display the appropriate Capital
\tname, State Population, and an image of the associated State Flower.\n
\t3. Provide a Bar graph of the top 5 populated States showing their
\toverall population.\n
\t4. Update the overall state population for a specific state.\n
\t5. Exit program\n
    """)

    return menu_user_input


def validate_user_input(choice):
    """
    This uses the return value of print_menu function
    and validates the input to the selection choices available
    """

    valid_selection = False
    try:
        selection = int(choice)
        if 0 < selection <= 5:
            valid_selection = True
        else:
            valid_selection = False

    except ValueError:
        print("Invalid input. Please enter integer value only")
    return valid_selection


def main():
    """
    Main entry point
    Keeps prompting until the user enters a valid menu selection.
    """

    print_welcome_message()

    while True:
        user_input = print_menu()

        if not validate_user_input(user_input):
            continue

        match user_input:
            case "1":
                option_1_module.print_states()
            case "2":
                option_2_module.main()
            case "3":
                option_3_module.main()
            case "4":
                option_4_module.main()
            case "5":
                print("Thank you for using this program! Now terminating...")
                return


if __name__ == "__main__":
    main()
