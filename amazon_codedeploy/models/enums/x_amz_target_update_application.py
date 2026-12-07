from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateApplication(str, Enum):
    CODE_DEPLOY_20141006_UPDATE_APPLICATION = "CodeDeploy_20141006.UpdateApplication"

    __str__ = str.__str__


XAmzTargetUpdateApplicationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateApplication | str, open_enum_validator(XAmzTargetUpdateApplication)
]
