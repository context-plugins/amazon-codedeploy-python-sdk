from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEcsTarget(str, Enum):
    """The status an Amazon ECS deployment's target ECS application."""

    PENDING = "Pending"
    IN_PROGRESS = "InProgress"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"
    SKIPPED = "Skipped"
    UNKNOWN = "Unknown"
    READY = "Ready"

    __str__ = str.__str__


StatusEcsTargetOrStr: TypeAlias = Annotated[StatusEcsTarget | str, open_enum_validator(StatusEcsTarget)]
