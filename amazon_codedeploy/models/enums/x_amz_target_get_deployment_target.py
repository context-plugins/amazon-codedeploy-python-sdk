from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDeploymentTarget(str, Enum):
    CODE_DEPLOY_20141006_GET_DEPLOYMENT_TARGET = "CodeDeploy_20141006.GetDeploymentTarget"

    __str__ = str.__str__


XAmzTargetGetDeploymentTargetOrStr: TypeAlias = Annotated[
    XAmzTargetGetDeploymentTarget | str, open_enum_validator(XAmzTargetGetDeploymentTarget)
]
