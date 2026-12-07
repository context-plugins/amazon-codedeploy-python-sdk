from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusPutLifecycleEventHookExecutionStatusInput(str, Enum):
    """The result of a Lambda function that validates a deployment lifecycle event. The values listed in Valid Values
    are valid for lifecycle statuses in general; however, only Succeeded and Failed can be passed successfully in your
    API call."""

    PENDING = "Pending"
    IN_PROGRESS = "InProgress"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"
    SKIPPED = "Skipped"
    UNKNOWN = "Unknown"

    __str__ = str.__str__


StatusPutLifecycleEventHookExecutionStatusInputOrStr: TypeAlias = Annotated[
    StatusPutLifecycleEventHookExecutionStatusInput | str,
    open_enum_validator(StatusPutLifecycleEventHookExecutionStatusInput),
]
