def sum_only_ints(*args) -> int:
    total = 0
    for item in args:
        if type(item) is int:
            total += item
    return total


def build_user_profile(**kwargs) -> dict:
    return {key: value for key, value in kwargs.items() if value is not None}