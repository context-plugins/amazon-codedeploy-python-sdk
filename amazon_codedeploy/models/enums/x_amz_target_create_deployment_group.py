from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateDeploymentGroup(str, Enum):
    CODE_DEPLOY_20141006_CREATE_DEPLOYMENT_GROUP = "CodeDeploy_20141006.CreateDeploymentGroup"

    __str__ = str.__str__


XAmzTargetCreateDeploymentGroupOrStr: TypeAlias = Annotated[
    XAmzTargetCreateDeploymentGroup | str, open_enum_validator(XAmzTargetCreateDeploymentGroup)
]
