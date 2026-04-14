import numpy as np

def create_empty_grid(size=10):
    grid = np.zeros((size, size))
    start = (0, 0)
    goal = (size-1, size-1)
    return grid, start, goal