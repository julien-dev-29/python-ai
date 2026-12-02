from collections.abc import Iterable

def jr_filter(function_to_apply, iterable):

    if not isinstance(iterable, Iterable):
        return None
    
    if not callable(function_to_apply) and function_to_apply is not None:
        return None

    if function_to_apply is None:
        return (item for item in iterable if item)

    return (item for item in iterable if function_to_apply(item))