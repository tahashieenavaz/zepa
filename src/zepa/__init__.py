from torchvision.transforms import v2
from torchvision.transforms.v2._transform import Transform as TorchvisionTransform
from zepa.helpers import (
    is_list_or_tuple,
    to_list,
    to_int,
    is_str,
    build_static_mappings,
    split_once,
    first,
    second,
)

ZepaTransformsType = str | TorchvisionTransform | list[list | TorchvisionTransform]


def zepa(transforms: ZepaTransformsType):
    if not is_list_or_tuple(transforms):
        transforms = to_list(transforms)

    pipeline = []
    static_mappings = build_static_mappings()

    for transform in transforms:
        if is_str(transform):
            transform = transform.lower()
            has_arguments = ":" in transform

            if has_arguments:
                splitted = split_once(transform, ":")
                transform_key = first(splitted)
                arguments = to_int(second(splitted).split("|"))
                if transform_key == "resize":
                    pipeline.append(v2.Resize(size=arguments[::-1]))
            else:
                transform_key = transform
                if transform in static_mappings:
                    pipeline.append(static_mappings[transform])
        elif issubclass(transform, TorchvisionTransform):
            pipeline.append(transform())
        elif isinstance(transform, TorchvisionTransform):
            pipeline.append(transform)

    return v2.Compose(pipeline)
