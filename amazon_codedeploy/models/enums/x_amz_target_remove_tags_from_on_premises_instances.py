from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRemoveTagsFromOnPremisesInstances(str, Enum):
    CODE_DEPLOY_20141006_REMOVE_TAGS_FROM_ON_PREMISES_INSTANCES = "CodeDeploy_20141006.RemoveTagsFromOnPremisesInstances"

    __str__ = str.__str__


XAmzTargetRemoveTagsFromOnPremisesInstancesOrStr: TypeAlias = Annotated[
    XAmzTargetRemoveTagsFromOnPremisesInstances | str, open_enum_validator(XAmzTargetRemoveTagsFromOnPremisesInstances)
]
