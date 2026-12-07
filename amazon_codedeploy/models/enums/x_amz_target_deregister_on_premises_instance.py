from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeregisterOnPremisesInstance(str, Enum):
    CODE_DEPLOY_20141006_DEREGISTER_ON_PREMISES_INSTANCE = "CodeDeploy_20141006.DeregisterOnPremisesInstance"

    __str__ = str.__str__


XAmzTargetDeregisterOnPremisesInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetDeregisterOnPremisesInstance | str, open_enum_validator(XAmzTargetDeregisterOnPremisesInstance)
]
