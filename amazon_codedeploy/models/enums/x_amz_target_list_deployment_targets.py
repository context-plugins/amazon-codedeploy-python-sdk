from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDeploymentTargets(str, Enum):
    CODE_DEPLOY_20141006_LIST_DEPLOYMENT_TARGETS = "CodeDeploy_20141006.ListDeploymentTargets"

    __str__ = str.__str__


XAmzTargetListDeploymentTargetsOrStr: TypeAlias = Annotated[
    XAmzTargetListDeploymentTargets | str, open_enum_validator(XAmzTargetListDeploymentTargets)
]
