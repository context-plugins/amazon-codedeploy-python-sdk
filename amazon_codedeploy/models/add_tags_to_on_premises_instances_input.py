from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class AddTagsToOnPremisesInstancesInput(SdkBaseModel):
    tags: list[TagModel]
    """The tag key-value pairs to add to the on-premises instances. Keys and values are both required. Keys cannot be
    null or empty strings. Value-only tags are not allowed."""

    instance_names: list[str] = Field(alias="instanceNames")
    """The names of the on-premises instances to which to add tags."""


class AddTagsToOnPremisesInstancesInputDict(TypedDict):
    tags: list[TagModelDict]
    instance_names: list[str]
