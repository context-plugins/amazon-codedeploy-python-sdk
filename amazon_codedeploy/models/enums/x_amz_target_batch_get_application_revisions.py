from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchGetApplicationRevisions(str, Enum):
    CODE_DEPLOY_20141006_BATCH_GET_APPLICATION_REVISIONS = "CodeDeploy_20141006.BatchGetApplicationRevisions"

    __str__ = str.__str__


XAmzTargetBatchGetApplicationRevisionsOrStr: TypeAlias = Annotated[
    XAmzTargetBatchGetApplicationRevisions | str, open_enum_validator(XAmzTargetBatchGetApplicationRevisions)
]
