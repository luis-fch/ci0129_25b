import timeit

import numpy as np
from algoritmos import ids, ids_star


def get_inversions_count(state: np.ndarray) -> int:
    """
    Count inversions in the state.
    An inversion is when a higher numbered tile precedes a lower numbered tile.
    The blank tile (0) is not counted.

    :param state: 2D numpy array representing the puzzle state
    :return: Number of inversions
    """
    one_d_state: np.ndarray = state.flatten()
    len_state: int = len(one_d_state)
    blank_tile: int = 0
    inv_count: int = 0
    for i in range(len_state):
        for j in range(i + 1, len_state):
            if (
                one_d_state[i] != blank_tile
                and one_d_state[j] != blank_tile
                and one_d_state[i] > one_d_state[j]
            ):
                inv_count += 1
    return inv_count


def is_solvable(state: np.ndarray) -> bool:
    """
    Check if the given 8-puzzle state is solvable.
    An 8-puzzle is solvable if the number of inversions is even.

    :param state: 2D numpy array representing the puzzle state
    :return: True if solvable, False otherwise
    """
    inversions: int = get_inversions_count(state)
    return inversions % 2 == 0


def main():
    goal_state: np.ndarray = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 0]])
    # Generate a random initial state on each run
    while True:
        initial_state: np.ndarray = np.random.permutation(9).reshape((3, 3))
        if is_solvable(initial_state):
            break
    print(f"Initial State:\n{initial_state}", end="\n\n")

    # IDS
    print("Searching solution using IDS...")
    start_time = timeit.default_timer()
    result_ids = ids.iterative_deepening_search(initial_state, goal_state)
    time = timeit.default_timer() - start_time
    if result_ids is None:
        print("No solution found.")
    else:
        print(f"Solution path: {result_ids} found in {time:.6f} seconds.", end="\n\n")

    # IDA*
    print("Searching solution using IDA*...")
    start_time = timeit.default_timer()
    result_ids_star = ids_star.iterative_deepening_astar(initial_state, goal_state)
    time = timeit.default_timer() - start_time
    if result_ids_star is None:
        print("No solution found.")
    else:
        print(f"Solution path: {result_ids_star} found in {time:.6f} seconds.")


if __name__ == "__main__":
    main()
