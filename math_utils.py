import math as mp


def calculate_mean(values: list[float]) -> float:
    """Return the arithmetic mean of a non-empty list of numbers."""
    if not values:
        raise ValueError("values cannot be empty")
    s = 0.0
    for i in range(len(values)):
        s += values[i]
    return s/len(values)


def calculate_variance(values, ddof=0):
    """Return the arithmetic mean of a non-empty list of numbers."""
    s = 0.0
    if (len(values) == ddof):
        raise ValueError
    for i in range(len(values)):
        s += (values[i]-calculate_mean(values))**2

    return s/(len(values)-ddof)
