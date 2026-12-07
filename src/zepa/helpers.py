from functools import cache


def split(string, character, max_splits: int = None):
    return string.split(character, max_splits)


def is_list_or_tuple(obj):
    if isinstance(obj, list) or isinstance(obj, tuple):
        return True

    return False


def to_list(obj: any):
    return [obj]


def to_int(collection: list[str]) -> list[int]:
    return list(map(lambda x: int(x), collection))


def is_str(obj: any):
    return isinstance(obj, str)


@cache
def transform_identifier_list() -> list[str]:
    import zepa.identifiers as zepa_identifiers

    identifier_names = dir(zepa_identifiers)
    filtered_names = filter(
        lambda x: not x.startswith("__") or not x.endswith("__"),
        identifier_names,
    )
    return list(filtered_names)


@cache
def build_static_mappings():
    import zepa.identifiers as zepa_identifiers
    import zepa.transforms as zepa_transforms

    transform_mappings = {}
    for identifier in transform_identifier_list():
        for key in getattr(zepa_identifiers, identifier):
            transform_mappings[key] = getattr(zepa_transforms, identifier)
    return transform_mappings


def first(collection):
    return collection[0]


def second(collection):
    return collection[1]


def split_once(string, character):
    return split(string=string, character=character, max_splits=1)
