from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_tag_filter import Ec2TagFilter, Ec2TagFilterDict


class Ec2TagSet(SdkBaseModel):
    ec2_tag_set_list: Optional[list[list[Ec2TagFilter]]] = Field(default=UNSET, alias="ec2TagSetList")
    """A list that contains other lists of Amazon EC2 instance tag groups. For an instance to be included in the
    deployment group, it must be identified by all of the tag groups in the list."""


class Ec2TagSetDict(TypedDict):
    ec2_tag_set_list: NotRequired[list[list[Ec2TagFilterDict]]]
