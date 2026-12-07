from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDeploymentInstances(str, Enum):
    CODE_DEPLOY_20141006_LIST_DEPLOYMENT_INSTANCES = "CodeDeploy_20141006.ListDeploymentInstances"

    __str__ = str.__str__


XAmzTargetListDeploymentInstancesOrStr: TypeAlias = Annotated[
    XAmzTargetListDeploymentInstances | str, open_enum_validator(XAmzTargetListDeploymentInstances)
]
