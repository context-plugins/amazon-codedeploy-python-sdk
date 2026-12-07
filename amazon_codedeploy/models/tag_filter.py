from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_tag_filter import TypeTagFilterOrStr


class TagFilter(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The on-premises instance tag filter key."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The on-premises instance tag filter value."""

    type_: Optional[TypeTagFilterOrStr] = Field(default=UNSET, alias="Type")
    """The on-premises instance tag filter type: KEY_ONLY: Key only. VALUE_ONLY: Value only. KEY_AND_VALUE: Key and
    value."""


class TagFilterDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
    type_: NotRequired[TypeTagFilterOrStr]
