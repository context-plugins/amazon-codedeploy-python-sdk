from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListApplicationRevisions(str, Enum):
    CODE_DEPLOY_20141006_LIST_APPLICATION_REVISIONS = "CodeDeploy_20141006.ListApplicationRevisions"

    __str__ = str.__str__


XAmzTargetListApplicationRevisionsOrStr: TypeAlias = Annotated[
    XAmzTargetListApplicationRevisions | str, open_enum_validator(XAmzTargetListApplicationRevisions)
]
