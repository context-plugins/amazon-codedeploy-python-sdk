from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopDeployment(str, Enum):
    CODE_DEPLOY_20141006_STOP_DEPLOYMENT = "CodeDeploy_20141006.StopDeployment"

    __str__ = str.__str__


XAmzTargetStopDeploymentOrStr: TypeAlias = Annotated[
    XAmzTargetStopDeployment | str, open_enum_validator(XAmzTargetStopDeployment)
]
