from my_modules import option_2_module
from my_modules import state_dictionary_module


def update_state_population(selected_state, new_pop_size):
    """
    Updates the population for the selected state and prints confirmation.
    """
    state_dictionary_module.states[selected_state]["population"] = new_pop_size


    print(
        f"{selected_state} population updated \n"
        f"New population for {selected_state}: {state_dictionary_module.states[selected_state]['population']}\n"
    )

def main():
    while True:

        user_input = option_2_module.get_user_input()
        state = option_2_module.validate_user_input(user_input)

        if state is None:
            print("State not found. Please try again.\n")
            continue

        break
    while True:
        try:
            new_population = int(
                input(f"Enter new population for {state}: ")
            )
            if new_population <= 0:
                continue
            break
        except ValueError:
            print("Population must be a positive integer value. \n")

    update_state_population(state, new_population)


if __name__ == "__main__":
    main()