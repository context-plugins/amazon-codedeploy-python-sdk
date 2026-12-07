from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchGetDeploymentTargets(str, Enum):
    CODE_DEPLOY_20141006_BATCH_GET_DEPLOYMENT_TARGETS = "CodeDeploy_20141006.BatchGetDeploymentTargets"

    __str__ = str.__str__


XAmzTargetBatchGetDeploymentTargetsOrStr: TypeAlias = Annotated[
    XAmzTargetBatchGetDeploymentTargets | str, open_enum_validator(XAmzTargetBatchGetDeploymentTargets)
]
