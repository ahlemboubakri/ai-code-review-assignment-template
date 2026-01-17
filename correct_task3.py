from statistics import mean


def average_valid_measurements(values):
    """
    Calculate the average of valid numeric measurements in the input list.

    Only non-None values that can be converted to float are included. Complex numbers
    are converted using their real part. Strings representing numeric values are allowed.
    Returns 0 if no valid numeric values are present.

    :param values: List of numeric values, numeric strings, or None
    :return: Average of valid numeric measurements

    """
    valid_values=[]
    for v in values:
        if v is None:
            continue
        try:
            if isinstance(v, complex):
                valid_values.append(float(v.real))
            else:
                valid_values.append(float(v))
        except (ValueError, TypeError):
            continue

    if not valid_values:
        return 0.0

    return mean(valid_values)
