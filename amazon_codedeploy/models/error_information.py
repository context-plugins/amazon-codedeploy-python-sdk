from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code import CodeOrStr


class ErrorInformation(SdkBaseModel):
    code: Optional[CodeOrStr] = UNSET
    """For more information, see Error Codes for CodeDeploy in the CodeDeploy User Guide. The error code:
    APPLICATION_MISSING: The application was missing. This error code is most likely raised if the application is
    deleted after the deployment is created, but before it is started. DEPLOYMENT_GROUP_MISSING: The deployment group
    was missing. This error code is most likely raised if the deployment group is deleted after the deployment is
    created, but before it is started. HEALTH_CONSTRAINTS: The deployment failed on too many instances to be
    successfully deployed within the instance health constraints s"""

    message: Optional[str] = UNSET
    """An accompanying error message."""


class ErrorInformationDict(TypedDict):
    code: NotRequired[CodeOrStr]
    message: NotRequired[str]
