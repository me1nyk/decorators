def split_first_last(values: list[int]) -> tuple[int, list[int], int]:
    first, *middle, last = values

    return first, middle, last