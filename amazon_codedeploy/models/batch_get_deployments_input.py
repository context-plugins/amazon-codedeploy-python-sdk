from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetDeploymentsInput(SdkBaseModel):
    deployment_ids: list[str] = Field(alias="deploymentIds")
    """A list of deployment IDs, separated by spaces. The maximum number of deployment IDs you can specify is 25."""


class BatchGetDeploymentsInputDict(TypedDict):
    deployment_ids: list[str]
