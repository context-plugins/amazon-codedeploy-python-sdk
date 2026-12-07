from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeploymentInfo(str, Enum):
    """The current state of the deployment as a whole."""

    CREATED = "Created"
    QUEUED = "Queued"
    IN_PROGRESS = "InProgress"
    BAKING = "Baking"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"
    STOPPED = "Stopped"
    READY = "Ready"

    __str__ = str.__str__


StatusDeploymentInfoOrStr: TypeAlias = Annotated[StatusDeploymentInfo | str, open_enum_validator(StatusDeploymentInfo)]
