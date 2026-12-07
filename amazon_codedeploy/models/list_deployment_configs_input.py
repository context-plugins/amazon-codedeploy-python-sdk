from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListDeploymentConfigsInput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier returned from the previous ListDeploymentConfigs call. It can be used to return the next set of
    deployment configurations in the list."""


class ListDeploymentConfigsInputDict(TypedDict):
    next_token: NotRequired[str]
