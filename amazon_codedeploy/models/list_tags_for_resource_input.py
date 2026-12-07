from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForResourceInput(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The ARN of a CodeDeploy resource. ListTagsForResource returns all the tags associated with the resource that is
    identified by the ResourceArn."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An identifier returned from the previous ListTagsForResource call. It can be used to return the next set of
    applications in the list."""


class ListTagsForResourceInputDict(TypedDict):
    resource_arn: str
    next_token: NotRequired[str]
