from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchGetDeployments(str, Enum):
    CODE_DEPLOY_20141006_BATCH_GET_DEPLOYMENTS = "CodeDeploy_20141006.BatchGetDeployments"

    __str__ = str.__str__


XAmzTargetBatchGetDeploymentsOrStr: TypeAlias = Annotated[
    XAmzTargetBatchGetDeployments | str, open_enum_validator(XAmzTargetBatchGetDeployments)
]
