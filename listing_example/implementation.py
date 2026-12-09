def clamp(value, lower, upper):
    """Keep a value inside an inclusive interval."""
    if lower > upper:
        raise ValueError("lower must be less than or equal to upper")

    limited = max(value, lower)
    return min(limited, upper)

def scale(value, factor):
    """Scale a value by a factor."""
    return value * factor
