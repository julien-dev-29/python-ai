from collections.abc import Iterable

def jr_map(function_to_apply, iterable):

    if not isinstance(iterable, Iterable):
        return None
    
    if not callable(function_to_apply) and function_to_apply is not None:
        return None
    
    return (
        item if function_to_apply is None else function_to_apply(item)
        for item in iterable
    )