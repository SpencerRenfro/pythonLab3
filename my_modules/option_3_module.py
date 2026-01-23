from my_modules import state_dictionary_module
import matplotlib.pyplot as plt

def find_5_most_populated_states():
    """
    This function finds the 5 most populated states
    and returns a list of the state names.
    """
    sorted_states = sorted(state_dictionary_module.states, key=lambda x: state_dictionary_module.states[x]['population'], reverse=True)
    return sorted_states[:5]

def main():
    """
    This function is the main function for option 3.
    It calls the find_5_most_populated_states function
    and then plots the bar graph.
    """
    # list of the state name: categories
    states_list = find_5_most_populated_states()

    #list of their corersponding populations
    states_populations = [state_dictionary_module.states[state]['population'] for state in states_list]
    #plt.bar
    plt.bar(states_list, states_populations)
    plt.xlabel('States')
    plt.ylabel('Population')
    plt.title('Top 5 Populated States')
    plt.show()

    
if __name__ == "__main__":
    main()