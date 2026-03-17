def sum_only_ints(*args) -> int:
    """
    Return the sum of all positional arguments that are exactly of type `int`.

    Rules:
        - Only count values whose type is exactly `int` (use `type()`, not `isinstance()`).
        - `bool` values must NOT be counted even though `bool` is a subclass of `int`.

    Example:
        >>> sum_only_ints(1, "a", 2, 3.5, True, 4)
        7
    """
    sum_MY = 0
    for x in args:
        if type(x) == int:
            sum_MY = sum_MY + x
    return sum_MY

def build_user_profile(**kwargs) -> dict:
    """
    Return a new dictionary containing only the keys whose value is not None.

    Example:
        >>> build_user_profile(name="Anna", age=20, city=None)
        {'name': 'Anna', 'age': 20}
    """
    my_dict = {}

    for key, value in kwargs.items():
        if value != None:
            my_dict[key] = value
        else:
            continue

    return my_dict

print(build_user_profile(name="Anna", age=20, city=None))
