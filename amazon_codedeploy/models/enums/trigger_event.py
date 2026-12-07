from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TriggerEvent(str, Enum):
    DEPLOYMENT_START = "DeploymentStart"
    DEPLOYMENT_SUCCESS = "DeploymentSuccess"
    DEPLOYMENT_FAILURE = "DeploymentFailure"
    DEPLOYMENT_STOP = "DeploymentStop"
    DEPLOYMENT_ROLLBACK = "DeploymentRollback"
    DEPLOYMENT_READY = "DeploymentReady"
    INSTANCE_START = "InstanceStart"
    INSTANCE_SUCCESS = "InstanceSuccess"
    INSTANCE_FAILURE = "InstanceFailure"
    INSTANCE_READY = "InstanceReady"

    __str__ = str.__str__


TriggerEventOrStr: TypeAlias = Annotated[TriggerEvent | str, open_enum_validator(TriggerEvent)]
