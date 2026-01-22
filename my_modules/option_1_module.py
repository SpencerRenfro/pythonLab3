from my_modules import state_dictionary_module


def print_states():
    for state in state_dictionary_module.states:

        print(
            f"{state} | "
            f"Capital: {state_dictionary_module.states[state]['capital']} | "
            f"Population: {state_dictionary_module.states[state]['population']:,} | "
            f"Flower: {state_dictionary_module.states[state]['flower']}"
        )