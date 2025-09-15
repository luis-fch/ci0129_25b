"""
This module implements the Iterative Deepening A* (IDA*) search algorithm using the Manhattan distance heuristic to solve the 8-puzzle game.
"""

import numpy as np

from algoritmos.ids_utils import (
    GRID_LENGTH,
    MOVEMENTS,
    find_zero_indices,
    is_valid_move,
)


def manhattan_distance(state: np.ndarray, goal_state: np.ndarray) -> int:
    """
    Calculate the Manhattan distance heuristic for the 8-puzzle.
    The Manhattan distance is the sum of the absolute differences between the current positions of the tiles and their goal positions.

    :param state: Current state of the puzzle as a 2D numpy array
    :param goal_state: Goal state of the puzzle as a 2D numpy array
    :return: Manhattan distance
    """
    distance = 0
    for i in range(GRID_LENGTH):
        for j in range(GRID_LENGTH):
            if state[i, j] != 0:  # Skip the blank tile
                goal_position = np.argwhere(goal_state == state[i, j])[0]
                distance += abs(i - goal_position[0]) + abs(j - goal_position[1])
    return distance


def f_cost(state: np.ndarray, g: int, goal_state: np.ndarray) -> int:
    """
    Calculate the f(n) = g(n) + h(n) cost function for IDA*.
    Here, g(n) is the cost to reach the current state (depth), and h(n) is the Manhattan distance heuristic.

    :param state: Current state of the puzzle as a 2D numpy array
    :param g: Cost to reach the current state (depth)
    :param goal_state: Goal state of the puzzle as a 2D numpy array
    :return: f(n) cost
    """
    distance: int = manhattan_distance(state, goal_state)
    return g + distance


def iterative_deepening_astar(
    initial: np.ndarray, goal: np.ndarray
) -> list[str] | None:
    """
    Perform the Iterative Deepening A* (IDA*) search algorithm to solve the 8-puzzle game.

    :param initial: Initial state of the puzzle as a 2D numpy array
    :param goal: Goal state of the puzzle as a 2D numpy array
    :return: List of moves to reach the goal state or None if no solution is found
    """
    threshold: float = manhattan_distance(initial, goal)

    def dls_astar(
        state: np.ndarray, depth: int, path: list[str], visited: set, threshold: float
    ) -> tuple[list[str] | None, float]:
        """
        Perform Depth-Limited Search (DLS) with A* evaluation to find the solution path.

        :param state: Current state of the puzzle as a 2D numpy array
        :param depth: Cost to reach the current state (g(n))
        :param path: List of moves taken to reach the current state
        :param visited: Set of visited states to avoid cycles
        :param threshold: Current threshold for f(n)
        :return: List of moves to reach the goal state or None if no solution is found
        """
        f = f_cost(state, depth, goal)
        if f > threshold:
            return None, f
        if np.array_equal(state, goal):
            return path, f

        min_threshold: float = float("inf")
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
                    result, temp_threshold = dls_astar(
                        new_state, depth + 1, path + [move], visited, threshold
                    )
                    if result is not None:
                        return result, temp_threshold
                    if temp_threshold < min_threshold:
                        min_threshold = temp_threshold
                    visited.remove(state_tuple)
        return None, min_threshold

    while True:
        visited = {tuple(initial.flatten())}
        result, temp_threshold = dls_astar(initial, 0, [], visited, threshold)
        if result is not None:
            return result
        if temp_threshold == float("inf"):
            return None
        threshold = temp_threshold
