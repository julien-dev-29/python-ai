from collections.abc import Iterable

def jr_reduce(function_to_apply, iterable):

    if not isinstance(iterable, Iterable) or not callable(function_to_apply):
        return None

    iterator = iter(iterable)

    try:
        accumulator = next(iterator)
    except StopIteration:
        return None

    for item in iterator:
        accumulator = function_to_apply(accumulator, item)

    return accumulator