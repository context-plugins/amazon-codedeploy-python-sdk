from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDeploymentGroup(str, Enum):
    CODE_DEPLOY_20141006_GET_DEPLOYMENT_GROUP = "CodeDeploy_20141006.GetDeploymentGroup"

    __str__ = str.__str__


XAmzTargetGetDeploymentGroupOrStr: TypeAlias = Annotated[
    XAmzTargetGetDeploymentGroup | str, open_enum_validator(XAmzTargetGetDeploymentGroup)
]
