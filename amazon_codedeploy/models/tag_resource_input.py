from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceInput(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The ARN of a resource, such as a CodeDeploy application or deployment group."""

    tags: list[TagModel] = Field(alias="Tags")
    """A list of tags that TagResource associates with a resource. The resource is identified by the ResourceArn input
    parameter."""


class TagResourceInputDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]
