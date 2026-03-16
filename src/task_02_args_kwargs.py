def sum_only_ints(*args) -> int:
    suma = 0
    for i in args:
        if type(i) == int:
            suma += i
    return suma
    """
    Return the sum of all positional arguments that are exactly of type `int`.

    Rules:
        - Only count values whose type is exactly `int` (use `type()`, not `isinstance()`).
        - `bool` values must NOT be counted even though `bool` is a subclass of `int`.

    Example:
        >>> sum_only_ints(1, "a", 2, 3.5, True, 4)
        7
    """
    raise NotImplementedError


def build_user_profile(**kwargs) -> dict:
    d = {k : v for k, v in kwargs.items() if v is not None}
    return d

    """
    Return a new dictionary containing only the keys whose value is not None.

    Example:
        >>> build_user_profile(name="Anna", age=20, city=None)
        {'name': 'Anna', 'age': 20}
    """
    raise NotImplementedError
