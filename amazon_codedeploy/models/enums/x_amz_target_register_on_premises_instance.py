from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRegisterOnPremisesInstance(str, Enum):
    CODE_DEPLOY_20141006_REGISTER_ON_PREMISES_INSTANCE = "CodeDeploy_20141006.RegisterOnPremisesInstance"

    __str__ = str.__str__


XAmzTargetRegisterOnPremisesInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetRegisterOnPremisesInstance | str, open_enum_validator(XAmzTargetRegisterOnPremisesInstance)
]
