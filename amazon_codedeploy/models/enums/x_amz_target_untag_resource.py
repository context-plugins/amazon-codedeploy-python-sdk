from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUntagResource(str, Enum):
    CODE_DEPLOY_20141006_UNTAG_RESOURCE = "CodeDeploy_20141006.UntagResource"

    __str__ = str.__str__


XAmzTargetUntagResourceOrStr: TypeAlias = Annotated[
    XAmzTargetUntagResource | str, open_enum_validator(XAmzTargetUntagResource)
]
