from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInstanceSummary(str, Enum):
    """The deployment status for this instance: Pending: The deployment is pending for this instance. In Progress: The
    deployment is in progress for this instance. Succeeded: The deployment has succeeded for this instance. Failed: The
    deployment has failed for this instance. Skipped: The deployment has been skipped for this instance. Unknown: The
    deployment status is unknown for this instance."""

    PENDING = "Pending"
    IN_PROGRESS = "InProgress"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"
    SKIPPED = "Skipped"
    UNKNOWN = "Unknown"
    READY = "Ready"

    __str__ = str.__str__


StatusInstanceSummaryOrStr: TypeAlias = Annotated[
    StatusInstanceSummary | str, open_enum_validator(StatusInstanceSummary)
]
