from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.compute_platform_variant_veytha import ComputePlatformVariantVeythaOrStr
from .tag_model import TagModel, TagModelDict


class CreateApplicationInputAwsCodeDeployAwsCodedeployApi(SdkBaseModel):
    application_name: str = Field(alias="applicationName")
    """The name of the application. This name must be unique with the applicable user or Amazon Web Services account."""

    compute_platform: Optional[ComputePlatformVariantVeythaOrStr] = Field(default=UNSET, alias="computePlatform")
    """The destination platform type for the deployment (Lambda, Server, or ECS)."""

    tags: Optional[list[TagModel]] = UNSET
    """The metadata that you apply to CodeDeploy applications to help you organize and categorize them. Each tag
    consists of a key and an optional value, both of which you define."""


class CreateApplicationInputAwsCodeDeployAwsCodedeployApiDict(TypedDict):
    application_name: str
    compute_platform: NotRequired[ComputePlatformVariantVeythaOrStr]
    tags: NotRequired[list[TagModelDict]]
