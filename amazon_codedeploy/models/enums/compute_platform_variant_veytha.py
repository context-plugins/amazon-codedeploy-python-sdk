from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComputePlatformVariantVeytha(str, Enum):
    """The destination platform type for the deployment (Lambda, Server, or ECS)."""

    SERVER = "Server"
    LAMBDA = "Lambda"
    ECS = "ECS"

    __str__ = str.__str__


ComputePlatformVariantVeythaOrStr: TypeAlias = Annotated[
    ComputePlatformVariantVeytha | str, open_enum_validator(ComputePlatformVariantVeytha)
]
