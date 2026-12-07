from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComputePlatformCreateApplicationInput(str, Enum):
    """The destination platform type for the deployment (Lambda, Server, or ECS)."""

    SERVER = "Server"
    LAMBDA = "Lambda"
    ECS = "ECS"

    __str__ = str.__str__


ComputePlatformCreateApplicationInputOrStr: TypeAlias = Annotated[
    ComputePlatformCreateApplicationInput | str, open_enum_validator(ComputePlatformCreateApplicationInput)
]
