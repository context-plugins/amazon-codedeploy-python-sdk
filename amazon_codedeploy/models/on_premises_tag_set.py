from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_filter import TagFilter, TagFilterDict


class OnPremisesTagSet(SdkBaseModel):
    on_premises_tag_set_list: Optional[list[list[TagFilter]]] = Field(default=UNSET, alias="onPremisesTagSetList")
    """A list that contains other lists of on-premises instance tag groups. For an instance to be included in the
    deployment group, it must be identified by all of the tag groups in the list."""


class OnPremisesTagSetDict(TypedDict):
    on_premises_tag_set_list: NotRequired[list[list[TagFilterDict]]]
