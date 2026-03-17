def transform_and_filter(values: list[int], transform, predicate) -> list[int]:
    return list(filter(predicate, map(transform, values)))