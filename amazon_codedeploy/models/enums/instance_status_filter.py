from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceStatusFilter(str, Enum):
    PENDING = "Pending"
    IN_PROGRESS = "InProgress"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"
    SKIPPED = "Skipped"
    UNKNOWN = "Unknown"
    READY = "Ready"

    __str__ = str.__str__


InstanceStatusFilterOrStr: TypeAlias = Annotated[InstanceStatusFilter | str, open_enum_validator(InstanceStatusFilter)]
