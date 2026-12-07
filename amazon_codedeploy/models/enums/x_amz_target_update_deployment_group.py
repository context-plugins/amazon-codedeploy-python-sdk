from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDeploymentGroup(str, Enum):
    CODE_DEPLOY_20141006_UPDATE_DEPLOYMENT_GROUP = "CodeDeploy_20141006.UpdateDeploymentGroup"

    __str__ = str.__str__


XAmzTargetUpdateDeploymentGroupOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDeploymentGroup | str, open_enum_validator(XAmzTargetUpdateDeploymentGroup)
]
