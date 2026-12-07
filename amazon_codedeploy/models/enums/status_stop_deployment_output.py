from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStopDeploymentOutput(str, Enum):
    """The status of the stop deployment operation: Pending: The stop operation is pending. Succeeded: The stop
    operation was successful."""

    PENDING = "Pending"
    SUCCEEDED = "Succeeded"

    __str__ = str.__str__


StatusStopDeploymentOutputOrStr: TypeAlias = Annotated[
    StatusStopDeploymentOutput | str, open_enum_validator(StatusStopDeploymentOutput)
]
