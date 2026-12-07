def is_list_or_tuple(obj):
    if isinstance(obj, list) or isinstance(obj, tuple):
        return True

    return False


def to_list(obj: any):
    return [obj]


def is_str(obj: any):
    return isinstance(obj, str)


def build_mappings():
    import identifiers as zepa_identifiers
    import transforms as zepa_transforms

    transform_mappings = {}

    for identifier in zepa_identifiers:
        print(identifier)
