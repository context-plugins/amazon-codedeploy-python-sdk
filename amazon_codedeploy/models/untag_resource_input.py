from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceInput(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) that specifies from which resource to disassociate the tags with the keys in the
    TagKeys input parameter."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """A list of keys of Tag objects. The Tag objects identified by the keys are disassociated from the resource
    specified by the ResourceArn input parameter."""


class UntagResourceInputDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
