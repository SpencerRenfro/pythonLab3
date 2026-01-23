"""
This module is for running option 2 from
the selection menu.
"""

from my_modules import state_dictionary_module
import cv2
import matplotlib.pyplot as plt
from PIL import Image

def get_user_input():
    """
    This prompts the user for a state nam e or abbreviation,
    then returns that string.
    """
    state = input("""
    Enter a state name or state abbreviation
    """)
    return state


def validate_user_input(input_state):
    """
    Takes the user input, which is either
     a state name or abbreviation of a state,
     converts it to upper, then searches the states
     dictionary for a match
    """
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
    gets user input, validates it, and loops if inccorect input
    is entered. Then prints the state information.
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
        ##add the path for the flower_images folder
        path = "./flower_images/"
        '''
        img = plt.imread(path + state_dictionary_module.states[state]['path'])
        resized = cv2.resize(img, (600,400))
        plt.imshow(state, resized)
        '''
        ##Use PIL
        img = Image.open(path + state_dictionary_module.states[state]['path'])
        img.resize((600,400))
        img.show()
        break


if __name__ == "__main__":
    main()