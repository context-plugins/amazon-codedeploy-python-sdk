from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComputePlatform(str, Enum):
    """The destination platform type for deployment of the application (Lambda or Server)."""

    SERVER = "Server"
    LAMBDA = "Lambda"
    ECS = "ECS"

    __str__ = str.__str__


ComputePlatformOrStr: TypeAlias = Annotated[ComputePlatform | str, open_enum_validator(ComputePlatform)]
