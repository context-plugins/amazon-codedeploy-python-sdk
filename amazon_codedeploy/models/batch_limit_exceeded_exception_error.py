from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchLimitExceededExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message that corresponds to the exception thrown by CodeDeploy."""


class BatchLimitExceededExceptionErrorDict(TypedDict):
    message: NotRequired[str]
