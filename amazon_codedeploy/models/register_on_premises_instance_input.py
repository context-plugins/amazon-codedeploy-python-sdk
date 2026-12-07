from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterOnPremisesInstanceInput(SdkBaseModel):
    instance_name: str = Field(alias="instanceName")
    """The name of the on-premises instance to register."""

    iam_session_arn: Optional[str] = Field(default=UNSET, alias="iamSessionArn")
    """The ARN of the IAM session to associate with the on-premises instance."""

    iam_user_arn: Optional[str] = Field(default=UNSET, alias="iamUserArn")
    """The ARN of the user to associate with the on-premises instance."""


class RegisterOnPremisesInstanceInputDict(TypedDict):
    instance_name: str
    iam_session_arn: NotRequired[str]
    iam_user_arn: NotRequired[str]
