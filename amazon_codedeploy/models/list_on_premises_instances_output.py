from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListOnPremisesInstancesOutput(SdkBaseModel):
    instance_names: Optional[list[str]] = Field(default=UNSET, alias="instanceNames")
    """The list of matching on-premises instance names."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent list
    on-premises instances call to return the next set of on-premises instances in the list."""


class ListOnPremisesInstancesOutputDict(TypedDict):
    instance_names: NotRequired[list[str]]
    next_token: NotRequired[str]
