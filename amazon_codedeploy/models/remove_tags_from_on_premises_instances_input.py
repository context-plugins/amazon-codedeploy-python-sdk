from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class RemoveTagsFromOnPremisesInstancesInput(SdkBaseModel):
    tags: list[TagModel]
    """The tag key-value pairs to remove from the on-premises instances."""

    instance_names: list[str] = Field(alias="instanceNames")
    """The names of the on-premises instances from which to remove tags."""


class RemoveTagsFromOnPremisesInstancesInputDict(TypedDict):
    tags: list[TagModelDict]
    instance_names: list[str]
