from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchGetDeploymentInstances(str, Enum):
    CODE_DEPLOY_20141006_BATCH_GET_DEPLOYMENT_INSTANCES = "CodeDeploy_20141006.BatchGetDeploymentInstances"

    __str__ = str.__str__


XAmzTargetBatchGetDeploymentInstancesOrStr: TypeAlias = Annotated[
    XAmzTargetBatchGetDeploymentInstances | str, open_enum_validator(XAmzTargetBatchGetDeploymentInstances)
]
