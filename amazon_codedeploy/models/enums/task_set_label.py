from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskSetLabel(str, Enum):
    """A label that identifies whether the ECS task set is an original target (BLUE) or a replacement target (GREEN)."""

    BLUE = "Blue"
    GREEN = "Green"

    __str__ = str.__str__


TaskSetLabelOrStr: TypeAlias = Annotated[TaskSetLabel | str, open_enum_validator(TaskSetLabel)]
