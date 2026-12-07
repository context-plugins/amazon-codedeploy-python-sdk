from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListOnPremisesInstances(str, Enum):
    CODE_DEPLOY_20141006_LIST_ON_PREMISES_INSTANCES = "CodeDeploy_20141006.ListOnPremisesInstances"

    __str__ = str.__str__


XAmzTargetListOnPremisesInstancesOrStr: TypeAlias = Annotated[
    XAmzTargetListOnPremisesInstances | str, open_enum_validator(XAmzTargetListOnPremisesInstances)
]
