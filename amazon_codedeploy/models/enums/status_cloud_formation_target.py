from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCloudFormationTarget(str, Enum):
    """The status of an CloudFormation blue/green deployment's target application."""

    PENDING = "Pending"
    IN_PROGRESS = "InProgress"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"
    SKIPPED = "Skipped"
    UNKNOWN = "Unknown"
    READY = "Ready"

    __str__ = str.__str__


StatusCloudFormationTargetOrStr: TypeAlias = Annotated[
    StatusCloudFormationTarget | str, open_enum_validator(StatusCloudFormationTarget)
]
