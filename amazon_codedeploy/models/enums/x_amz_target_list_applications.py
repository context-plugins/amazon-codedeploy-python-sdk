from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListApplications(str, Enum):
    CODE_DEPLOY_20141006_LIST_APPLICATIONS = "CodeDeploy_20141006.ListApplications"

    __str__ = str.__str__


XAmzTargetListApplicationsOrStr: TypeAlias = Annotated[
    XAmzTargetListApplications | str, open_enum_validator(XAmzTargetListApplications)
]
