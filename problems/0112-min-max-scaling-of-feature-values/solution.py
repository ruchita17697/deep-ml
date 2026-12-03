
def min_max(x: list[float]) -> list[float]:
    """
    Perform Min-Max normalization to scale values to [0, 1].
    """

    min_val = min(x)
    max_val = max(x)

    # Handle the case where all values are equal
    if max_val == min_val:
        return [0.0] * len(x)

    # Apply Min-Max normalization
    normalized = [(value - min_val) / (max_val - min_val) for value in x]

    return normalized
