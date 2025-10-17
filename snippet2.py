from collections.abc import Iterable

def findTotal(a):
    """
    Prints doubled sums.
    If `a` is a flat iterable of numbers (e.g., [1,2,3]), prints sum(a)*2 once.
    If `a` is a nested iterable (e.g., [[1,2,3],[4,5]]), prints sum(sublist)*2 for each sublist.
    """
    try:
        is_nested = all(isinstance(x, Iterable) and not isinstance(x, (str, bytes)) for x in a)
    except TypeError:
        # Non-iterable `a` -> treat as flat numerical input (will likely error on sum if not appropriate)
        is_nested = False

    if is_nested:
        for i in a:
            print(sum(i) * 2)
    else:
        print(sum(a) * 2)
