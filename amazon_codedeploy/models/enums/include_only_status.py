from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncludeOnlyStatus(str, Enum):
    CREATED = "Created"
    QUEUED = "Queued"
    IN_PROGRESS = "InProgress"
    BAKING = "Baking"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"
    STOPPED = "Stopped"
    READY = "Ready"

    __str__ = str.__str__


IncludeOnlyStatusOrStr: TypeAlias = Annotated[IncludeOnlyStatus | str, open_enum_validator(IncludeOnlyStatus)]
