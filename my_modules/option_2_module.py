from my_modules import state_dictionary_module


def get_user_input():
    state = input("""
    Enter a state name or state abbreviation
    """)
    return state


def validate_user_input(input_state):
    input_state = input_state.upper()

    for state in state_dictionary_module.states:

        if state == input_state.upper():
            return state
        elif state_dictionary_module.states[state]['abbr'] == input_state.upper():
            return state
    return None


def main():
    """
    Module-level main function.
    Can be run independently or called from main.py
    """
    while True:

        user_input = get_user_input()
        state = validate_user_input(user_input)

        if state is None:
            print("State not found.")
            continue

        print(
            f"{state} | "
            f"Capital: {state_dictionary_module.states[state]['capital']} | "
            f"Population: {state_dictionary_module.states[state]['population']:,} | "
            f"Flower: {state_dictionary_module.states[state]['flower']}"
        )
        break

if __name__ == "__main__":
    main()