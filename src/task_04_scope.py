DEFAULT_PREFIX = "ID"


def make_counter(start: int = 0):
    current = start

    def counter():
        nonlocal current

        current += 1

        return f"{DEFAULT_PREFIX}-{current}"

    return counter