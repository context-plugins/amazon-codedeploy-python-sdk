from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInstanceTarget(str, Enum):
    """The status an EC2/On-premises deployment's target instance."""

    PENDING = "Pending"
    IN_PROGRESS = "InProgress"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"
    SKIPPED = "Skipped"
    UNKNOWN = "Unknown"
    READY = "Ready"

    __str__ = str.__str__


StatusInstanceTargetOrStr: TypeAlias = Annotated[StatusInstanceTarget | str, open_enum_validator(StatusInstanceTarget)]
