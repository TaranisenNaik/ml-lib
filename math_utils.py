import math as mp


def calculate_mean(values: list[float]) -> float:
    """Return the arithmetic mean of a non-empty list of numbers."""
    if not values:
        raise ValueError("values cannot be empty")
    s = 0.0
    for i in range(len(values)):
        s += values[i]
    return s/len(values)


def calculate_weighted_mean(val, wt):
    s = 0
    w = 0
    for i in range(len(val)):
        s = s+val[i]*wt[i]
        w = w+wt[i]
    if (w == 0):
        raise ValueError
    return s/w


def calculate_variance(values, ddof=0):
    s = 0
    if (len(values) == ddof):
        raise ValueError
    for i in range(len(values)):
        s += (values[i]-calculate_mean(values))**2

    return s/(len(values)-ddof)


def calculate_std(values, ddof=0):
    return mp.sqrt(calculate_variance(values, ddof))
