from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceLabel(str, Enum):
    """A label that identifies whether the instance is an original target (BLUE) or a replacement target (GREEN)."""

    BLUE = "Blue"
    GREEN = "Green"

    __str__ = str.__str__


InstanceLabelOrStr: TypeAlias = Annotated[InstanceLabel | str, open_enum_validator(InstanceLabel)]
