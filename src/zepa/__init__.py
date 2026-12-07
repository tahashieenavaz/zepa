from torchvision.transforms import v2
from torchvision.transforms.v2._transform import Transform as TorchvisionTransform
from zepa.helpers import is_list_or_tuple, to_list, is_str

ZepaTransformsType = str | TorchvisionTransform | list[list | TorchvisionTransform]


def zepa(transforms: ZepaTransformsType):
    if not is_list_or_tuple(transforms):
        transforms = to_list(transforms)

    pipeline = []

    for transform in transforms:
        if is_str(transform):
            transform = transform.lower()
        elif issubclass(transform, TorchvisionTransform):
            pipeline.append(transform())
        elif isinstance(transform, TorchvisionTransform):
            pipeline.append(transform)

    return v2.Compose(pipeline)
