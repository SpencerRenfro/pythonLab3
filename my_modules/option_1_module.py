"""
This module is for option 1 of the selection
menu, it prints the states from the module
state_dictionary_module
"""
from my_modules import state_dictionary_module


def print_states():
    """
    This loops over the states dictionary from
    the state_dictionary_module and prints the
    output of all the states.
    """
    for state in state_dictionary_module.states:

        print(
            f"{state} | "
            f"Capital: {state_dictionary_module.states[state]['capital']} | "
            f"Population: {state_dictionary_module.states[state]['population']:,} | "
            f"Flower: {state_dictionary_module.states[state]['flower']}"
        )