import numpy as np

GRID_LENGTH: int = 3  # 3x3 grid
MOVEMENTS: dict = {"right": (0, 1), "left": (0, -1), "down": (1, 0), "up": (-1, 0)}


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
