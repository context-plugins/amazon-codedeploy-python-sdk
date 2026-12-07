from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusLifecycleEvent(str, Enum):
    """The deployment lifecycle event status: Pending: The deployment lifecycle event is pending. InProgress: The
    deployment lifecycle event is in progress. Succeeded: The deployment lifecycle event ran successfully. Failed: The
    deployment lifecycle event has failed. Skipped: The deployment lifecycle event has been skipped. Unknown: The
    deployment lifecycle event is unknown."""

    PENDING = "Pending"
    IN_PROGRESS = "InProgress"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"
    SKIPPED = "Skipped"
    UNKNOWN = "Unknown"

    __str__ = str.__str__


StatusLifecycleEventOrStr: TypeAlias = Annotated[StatusLifecycleEvent | str, open_enum_validator(StatusLifecycleEvent)]
