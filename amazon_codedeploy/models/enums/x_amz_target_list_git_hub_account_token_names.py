from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListGitHubAccountTokenNames(str, Enum):
    CODE_DEPLOY_20141006_LIST_GIT_HUB_ACCOUNT_TOKEN_NAMES = "CodeDeploy_20141006.ListGitHubAccountTokenNames"

    __str__ = str.__str__


XAmzTargetListGitHubAccountTokenNamesOrStr: TypeAlias = Annotated[
    XAmzTargetListGitHubAccountTokenNames | str, open_enum_validator(XAmzTargetListGitHubAccountTokenNames)
]
