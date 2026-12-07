from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListDeploymentGroupsInput(SdkBaseModel):
    application_name: str = Field(alias="applicationName")
    """The name of an CodeDeploy application associated with the user or Amazon Web Services account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier returned from the previous list deployment groups call. It can be used to return the next set of
    deployment groups in the list."""


class ListDeploymentGroupsInputDict(TypedDict):
    application_name: str
    next_token: NotRequired[str]
