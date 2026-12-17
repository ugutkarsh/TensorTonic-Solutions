import numpy as np

def select_by_index(arr: list, indices: list, axis: int) -> np.ndarray:
    """
    Returns a 2D float64 array of the selected rows or columns.
    """
    data = np.asarray(arr)
    idx = np.asarray(indices, dtype=np.intp)

    if axis == 0:
        selected = data[idx, :]
    elif axis == 1:
        selected = data[:, idx]
    else:
        raise ValueError("axis must be 0 or 1")

    return selected.astype(np.float64)
    pass
