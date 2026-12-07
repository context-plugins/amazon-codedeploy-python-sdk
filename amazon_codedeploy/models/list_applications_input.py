from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListApplicationsInput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier returned from the previous list applications call. It can be used to return the next set of
    applications in the list."""


class ListApplicationsInputDict(TypedDict):
    next_token: NotRequired[str]
