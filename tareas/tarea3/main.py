import numpy as np
from algoritmos import ids


# TODO: Add time tracking either here or preferably in each algorithm module since the I/O operations shouldn't be counted in the time.
def main():
    goal_state = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 0]])
    # Generate a random initial state on each run
    initial_state = np.random.permutation(9).reshape((3, 3))
    print(f"Initial State:\n{initial_state}")
    result = ids.iterative_deepening_search(initial_state, goal_state)
    if result is None:
        print("No solution found.")
    else:
        print(f"Solution found: {result}")


if __name__ == "__main__":
    main()
