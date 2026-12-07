from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteApplication(str, Enum):
    CODE_DEPLOY_20141006_DELETE_APPLICATION = "CodeDeploy_20141006.DeleteApplication"

    __str__ = str.__str__


XAmzTargetDeleteApplicationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteApplication | str, open_enum_validator(XAmzTargetDeleteApplication)
]
