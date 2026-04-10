"""Utility functions for dictionary operations."""


def sort_dict(data, by="key", reverse=False):
    """Sort a dictionary by keys or values.

    Args:
        data (dict): The dictionary to sort.
        by (str): Sort criterion - "key" or "value". Defaults to "key".
        reverse (bool): If True, sort in descending order. Defaults to False.

    Returns:
        dict: A new dictionary sorted by the specified criterion and order.

    Raises:
        TypeError: If data is not a dictionary.
        ValueError: If by is not "key" or "value".
    """
    if not isinstance(data, dict):
        raise TypeError(f"Expected dict, got {type(data).__name__}")

    if by not in ("key", "value"):
        raise ValueError(f"Invalid sort criterion '{by}'. Must be 'key' or 'value'.")

    if by == "key":
        sorted_items = sorted(data.items(), key=lambda item: item[0], reverse=reverse)
    else:
        sorted_items = sorted(data.items(), key=lambda item: item[1], reverse=reverse)

    return dict(sorted_items)
