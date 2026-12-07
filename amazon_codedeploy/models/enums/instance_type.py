from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceType(str, Enum):
    """Information about which environment an instance belongs to in a blue/green deployment. BLUE: The instance is part
    of the original environment. GREEN: The instance is part of the replacement environment."""

    BLUE = "Blue"
    GREEN = "Green"

    __str__ = str.__str__


InstanceTypeOrStr: TypeAlias = Annotated[InstanceType | str, open_enum_validator(InstanceType)]
