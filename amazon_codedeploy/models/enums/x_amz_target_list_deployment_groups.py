from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDeploymentGroups(str, Enum):
    CODE_DEPLOY_20141006_LIST_DEPLOYMENT_GROUPS = "CodeDeploy_20141006.ListDeploymentGroups"

    __str__ = str.__str__


XAmzTargetListDeploymentGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetListDeploymentGroups | str, open_enum_validator(XAmzTargetListDeploymentGroups)
]
