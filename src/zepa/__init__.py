from torchvision.transforms.v2._transform import Transform as TorchvisionTransform
from torchvision.transforms.v2 import Compose
from zepa.helpers import is_list_or_tuple, to_list

ZepaTransformsType = str | list[list | TorchvisionTransform] | TorchvisionTransform


def zepa(transforms: ZepaTransformsType):
    if not is_list_or_tuple(transforms):
        transforms = to_list(transforms)

    pipeline = []

    for index, transform in enumerate(transforms):
        pass

    return Compose(pipeline)
