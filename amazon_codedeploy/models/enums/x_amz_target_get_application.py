from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetApplication(str, Enum):
    CODE_DEPLOY_20141006_GET_APPLICATION = "CodeDeploy_20141006.GetApplication"

    __str__ = str.__str__


XAmzTargetGetApplicationOrStr: TypeAlias = Annotated[
    XAmzTargetGetApplication | str, open_enum_validator(XAmzTargetGetApplication)
]
