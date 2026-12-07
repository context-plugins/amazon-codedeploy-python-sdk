from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ListTagsForResourceOutput(SdkBaseModel):
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags returned by ListTagsForResource. The tags are associated with the resource identified by the input
    ResourceArn parameter."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent list
    application revisions call to return the next set of application revisions in the list."""


class ListTagsForResourceOutputDict(TypedDict):
    tags: NotRequired[list[TagModelDict]]
    next_token: NotRequired[str]
