import math as mp


def calculate_mean(values: list[float]) -> float:
    """Return the arithmetic mean of a non-empty list of numbers."""
    if not values:
        raise ValueError("values cannot be empty")
    s = 0.0
    for i in range(len(values)):
        s += values[i]
    return s/len(values)
