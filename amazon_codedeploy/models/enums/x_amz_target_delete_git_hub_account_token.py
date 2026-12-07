from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteGitHubAccountToken(str, Enum):
    CODE_DEPLOY_20141006_DELETE_GIT_HUB_ACCOUNT_TOKEN = "CodeDeploy_20141006.DeleteGitHubAccountToken"

    __str__ = str.__str__


XAmzTargetDeleteGitHubAccountTokenOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteGitHubAccountToken | str, open_enum_validator(XAmzTargetDeleteGitHubAccountToken)
]
