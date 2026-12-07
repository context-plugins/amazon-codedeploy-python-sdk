from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTagResource(str, Enum):
    CODE_DEPLOY_20141006_TAG_RESOURCE = "CodeDeploy_20141006.TagResource"

    __str__ = str.__str__


XAmzTargetTagResourceOrStr: TypeAlias = Annotated[
    XAmzTargetTagResource | str, open_enum_validator(XAmzTargetTagResource)
]
