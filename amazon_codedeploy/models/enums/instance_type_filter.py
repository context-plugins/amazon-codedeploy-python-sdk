from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceTypeFilter(str, Enum):
    BLUE = "Blue"
    GREEN = "Green"

    __str__ = str.__str__


InstanceTypeFilterOrStr: TypeAlias = Annotated[InstanceTypeFilter | str, open_enum_validator(InstanceTypeFilter)]
