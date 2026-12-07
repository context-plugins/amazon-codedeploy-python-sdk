from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDeploymentInstance(str, Enum):
    CODE_DEPLOY_20141006_GET_DEPLOYMENT_INSTANCE = "CodeDeploy_20141006.GetDeploymentInstance"

    __str__ = str.__str__


XAmzTargetGetDeploymentInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetGetDeploymentInstance | str, open_enum_validator(XAmzTargetGetDeploymentInstance)
]
