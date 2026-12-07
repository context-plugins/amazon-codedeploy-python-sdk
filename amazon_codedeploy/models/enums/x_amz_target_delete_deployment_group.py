from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDeploymentGroup(str, Enum):
    CODE_DEPLOY_20141006_DELETE_DEPLOYMENT_GROUP = "CodeDeploy_20141006.DeleteDeploymentGroup"

    __str__ = str.__str__


XAmzTargetDeleteDeploymentGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDeploymentGroup | str, open_enum_validator(XAmzTargetDeleteDeploymentGroup)
]
