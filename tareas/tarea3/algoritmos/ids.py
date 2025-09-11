"""
This module implements the Iterative Deepening Search (IDS) algorithm for the 8-puzzle game.
"""

import numpy as np

MOVEMENTS: dict = {"right": (0, 1), "left": (0, -1), "down": (1, 0), "up": (-1, 0)}
GRID_LENGTH: int = 3 # 3x3 grid


def is_valid_move(x: int, y: int) -> bool:
    """
    Check if the move is within the bounds of the 3x3 grid.

    :param x: The row index.
    :param y: The column index.
    :return: True if the move is valid, False otherwise.
    """
    return 0 <= x < GRID_LENGTH and 0 <= y < GRID_LENGTH


def find_zero_indices(state: np.ndarray) -> tuple[int, int]:
    """
    Find the position of the blank tile (0) in the 3x3 grid.

    :param state: The current state of the puzzle as a 3x3 numpy array.
    :return: A tuple (x, y) representing the row and column indices of the blank tile. Returns (-1, -1) if the blank tile is not found.
    """
    result = np.where(state == 0)
    if result[0].size > 0:
        return (result[0][0], result[1][0])
    return (-1, -1)


def iterative_deepening_search(
    initial: np.ndarray, goal: np.ndarray
) -> list[str] | None:
    """
    Perform Iterative Deepening Search (IDS) to find the solution path.

    :param initial: The initial state of the puzzle as a 3x3 numpy array.
    :param goal: The goal state of the puzzle as a 3x3 numpy array.
    :return: A list of moves to reach the goal state, or None if no solution is found.
    """

    def dls(
        state: np.ndarray, depth: int, path: list[str], visited: set
    ) -> list[str] | None:
        """
        Perform Depth-Limited Search (DLS) to find the solution path.

        :param state: The current state of the puzzle as a 3x3 numpy array.
        :param depth: The current depth limit.
        :param path: The list of moves taken to reach the current state.
        :param visited: A set of local visited states to avoid cycles. This set is reset for each depth level.
        :return: A list of moves to reach the goal state, or None if no solution is found within the depth limit.
        """
        if np.array_equal(state, goal):
            return path
        if depth <= 0:
            return None

        zero_x, zero_y = find_zero_indices(state)
        for move, (x, y) in MOVEMENTS.items():
            new_x, new_y = zero_x + x, zero_y + y
            if is_valid_move(new_x, new_y):
                new_state = state.copy()
                new_state[zero_x, zero_y], new_state[new_x, new_y] = (
                    new_state[new_x, new_y],
                    new_state[zero_x, zero_y],
                )
                state_tuple = tuple(new_state.flatten())
                if state_tuple not in visited:
                    visited.add(state_tuple)
                    result = dls(new_state, depth - 1, path + [move], visited)
                    if result is not None:
                        return result
                    visited.remove(state_tuple)
        return None

    depth = 0
    while True:
        print(f"Current depth: {depth}", end="\r")
        visited = {tuple(initial.flatten())}
        result = dls(initial, depth, [], visited)
        if result is not None:
            print()
            return result
        depth += 1
