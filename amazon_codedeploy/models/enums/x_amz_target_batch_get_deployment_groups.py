from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchGetDeploymentGroups(str, Enum):
    CODE_DEPLOY_20141006_BATCH_GET_DEPLOYMENT_GROUPS = "CodeDeploy_20141006.BatchGetDeploymentGroups"

    __str__ = str.__str__


XAmzTargetBatchGetDeploymentGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetBatchGetDeploymentGroups | str, open_enum_validator(XAmzTargetBatchGetDeploymentGroups)
]
