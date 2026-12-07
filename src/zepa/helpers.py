def is_list_or_tuple(obj):
    if isinstance(obj, list) or isinstance(obj, tuple):
        return True

    return False


def to_list(obj: any):
    return [obj]
