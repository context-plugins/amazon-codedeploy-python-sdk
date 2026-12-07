from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class Ec2TagFilter(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The tag filter key."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The tag filter value."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """The tag filter type: KEY_ONLY: Key only. VALUE_ONLY: Value only. KEY_AND_VALUE: Key and value."""


class Ec2TagFilterDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
    type_: NotRequired[TypeOrStr]
