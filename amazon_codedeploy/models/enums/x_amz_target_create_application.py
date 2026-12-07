from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateApplication(str, Enum):
    CODE_DEPLOY_20141006_CREATE_APPLICATION = "CodeDeploy_20141006.CreateApplication"

    __str__ = str.__str__


XAmzTargetCreateApplicationOrStr: TypeAlias = Annotated[
    XAmzTargetCreateApplication | str, open_enum_validator(XAmzTargetCreateApplication)
]
