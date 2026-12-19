import numpy as np

def row_summary(data: list, threshold: float) -> np.ndarray:
    """
    Returns a float64 array of shape (3, m, n): mask, any-row, all-row.
    """
    arr = np.asarray(data, dtype=np.float64)

    above = arr > threshold
    mask = above.astype(np.float64)

    any_row_cond = np.any(above, axis=1, keepdims=True)
    any_row = np.where(any_row_cond, arr, 0.0)

    all_row_cond = np.all(above, axis=1, keepdims=True)
    all_row = np.where(all_row_cond, arr, 0.0)

    return np.stack([mask, any_row, all_row], axis=0).astype(np.float64)
    pass
