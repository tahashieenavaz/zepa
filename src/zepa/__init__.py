from torchvision.transforms.v2._transform import Transform as TorchvisionTransform

ZepaTransformsType = str | list[list | TorchvisionTransform] | TorchvisionTransform


class Zepa:
    def __init__(self, transforms: ZepaTransformsType):
        pass
