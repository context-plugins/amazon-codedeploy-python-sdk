from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.compute_platform import ComputePlatformOrStr


class ApplicationInfo(SdkBaseModel):
    application_id: Optional[str] = Field(default=UNSET, alias="applicationId")
    """The application ID."""

    application_name: Optional[str] = Field(default=UNSET, alias="applicationName")
    """The application name."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createTime")
    """The time at which the application was created."""

    linked_to_git_hub: Optional[bool] = Field(default=UNSET, alias="linkedToGitHub")
    """True if the user has authenticated with GitHub for the specified application. Otherwise, false."""

    git_hub_account_name: Optional[str] = Field(default=UNSET, alias="gitHubAccountName")
    """The name for a connection to a GitHub account."""

    compute_platform: Optional[ComputePlatformOrStr] = Field(default=UNSET, alias="computePlatform")
    """The destination platform type for deployment of the application (Lambda or Server)."""


class ApplicationInfoDict(TypedDict):
    application_id: NotRequired[str]
    application_name: NotRequired[str]
    create_time: NotRequired[RFC3339DateTime]
    linked_to_git_hub: NotRequired[bool]
    git_hub_account_name: NotRequired[str]
    compute_platform: NotRequired[ComputePlatformOrStr]
