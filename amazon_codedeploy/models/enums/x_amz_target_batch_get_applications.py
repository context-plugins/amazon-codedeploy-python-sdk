from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchGetApplications(str, Enum):
    CODE_DEPLOY_20141006_BATCH_GET_APPLICATIONS = "CodeDeploy_20141006.BatchGetApplications"

    __str__ = str.__str__


XAmzTargetBatchGetApplicationsOrStr: TypeAlias = Annotated[
    XAmzTargetBatchGetApplications | str, open_enum_validator(XAmzTargetBatchGetApplications)
]
