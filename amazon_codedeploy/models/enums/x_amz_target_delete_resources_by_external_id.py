from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteResourcesByExternalId(str, Enum):
    CODE_DEPLOY_20141006_DELETE_RESOURCES_BY_EXTERNAL_ID = "CodeDeploy_20141006.DeleteResourcesByExternalId"

    __str__ = str.__str__


XAmzTargetDeleteResourcesByExternalIdOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteResourcesByExternalId | str, open_enum_validator(XAmzTargetDeleteResourcesByExternalId)
]
