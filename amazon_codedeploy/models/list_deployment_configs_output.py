from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListDeploymentConfigsOutput(SdkBaseModel):
    deployment_configs_list: Optional[list[str]] = Field(default=UNSET, alias="deploymentConfigsList")
    """A list of deployment configurations, including built-in configurations such as CodeDeployDefault.OneAtATime."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent list
    deployment configurations call to return the next set of deployment configurations in the list."""


class ListDeploymentConfigsOutputDict(TypedDict):
    deployment_configs_list: NotRequired[list[str]]
    next_token: NotRequired[str]
