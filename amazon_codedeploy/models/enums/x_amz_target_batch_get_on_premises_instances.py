from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchGetOnPremisesInstances(str, Enum):
    CODE_DEPLOY_20141006_BATCH_GET_ON_PREMISES_INSTANCES = "CodeDeploy_20141006.BatchGetOnPremisesInstances"

    __str__ = str.__str__


XAmzTargetBatchGetOnPremisesInstancesOrStr: TypeAlias = Annotated[
    XAmzTargetBatchGetOnPremisesInstances | str, open_enum_validator(XAmzTargetBatchGetOnPremisesInstances)
]
