from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetOnPremisesInstance(str, Enum):
    CODE_DEPLOY_20141006_GET_ON_PREMISES_INSTANCE = "CodeDeploy_20141006.GetOnPremisesInstance"

    __str__ = str.__str__


XAmzTargetGetOnPremisesInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetGetOnPremisesInstance | str, open_enum_validator(XAmzTargetGetOnPremisesInstance)
]
