from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeploymentWaitType(str, Enum):
    """The status of the deployment's waiting period. READY_WAIT indicates that the deployment is ready to start
    shifting traffic. TERMINATION_WAIT indicates that the traffic is shifted, but the original target is not
    terminated."""

    READY_WAIT = "READY_WAIT"
    TERMINATION_WAIT = "TERMINATION_WAIT"

    __str__ = str.__str__


DeploymentWaitTypeOrStr: TypeAlias = Annotated[DeploymentWaitType | str, open_enum_validator(DeploymentWaitType)]
