def double_result(func):
    def inner(*args, **kwargs):
        return func(*args, **kwargs) * 2
    return inner
@double_result
def add(a, b):
    return a + b

    """
    Decorator that multiplies the return value of `func` by 2.

    Example:
        >>> @double_result
        ... def add(a, b):
        ...     return a + b
        >>> add(2, 3)
        10
    """
    raise NotImplementedError


def repeat(times: int):
    def decorator(func):
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for _ in range(times)]
        return wrapper
    return decorator
@repeat(3)
def greet(name):
    return f"Hello, {name}!"

    """
    Decorator factory that calls the decorated function `times` times and
    returns a list of all results.

    The decorated function may accept any positional and keyword arguments.

    Args:
        times: How many times to call the function.

    Example:
        >>> @repeat(3)
        ... def say_hi():
        ...     return "hi"
        >>> say_hi()
        ['hi', 'hi', 'hi']

        >>> @repeat(2)
        ... def greet(name):
        ...     return f"Hello, {name}!"
        >>> greet("Ada")
        ['Hello, Ada!', 'Hello, Ada!']
    """
    raise NotImplementedError
