from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class InstanceInfo(SdkBaseModel):
    instance_name: Optional[str] = Field(default=UNSET, alias="instanceName")
    """The name of the on-premises instance."""

    iam_session_arn: Optional[str] = Field(default=UNSET, alias="iamSessionArn")
    """The ARN of the IAM session associated with the on-premises instance."""

    iam_user_arn: Optional[str] = Field(default=UNSET, alias="iamUserArn")
    """The user ARN associated with the on-premises instance."""

    instance_arn: Optional[str] = Field(default=UNSET, alias="instanceArn")
    """The ARN of the on-premises instance."""

    register_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="registerTime")
    """The time at which the on-premises instance was registered."""

    deregister_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="deregisterTime")
    """If the on-premises instance was deregistered, the time at which the on-premises instance was deregistered."""

    tags: Optional[list[TagModel]] = UNSET
    """The tags currently associated with the on-premises instance."""


class InstanceInfoDict(TypedDict):
    instance_name: NotRequired[str]
    iam_session_arn: NotRequired[str]
    iam_user_arn: NotRequired[str]
    instance_arn: NotRequired[str]
    register_time: NotRequired[RFC3339DateTime]
    deregister_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
