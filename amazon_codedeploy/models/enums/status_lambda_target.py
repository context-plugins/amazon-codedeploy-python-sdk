from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusLambdaTarget(str, Enum):
    """The status an Lambda deployment's target Lambda function."""

    PENDING = "Pending"
    IN_PROGRESS = "InProgress"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"
    SKIPPED = "Skipped"
    UNKNOWN = "Unknown"
    READY = "Ready"

    __str__ = str.__str__


StatusLambdaTargetOrStr: TypeAlias = Annotated[StatusLambdaTarget | str, open_enum_validator(StatusLambdaTarget)]
