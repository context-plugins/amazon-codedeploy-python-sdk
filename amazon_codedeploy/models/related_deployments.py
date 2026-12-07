from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RelatedDeployments(SdkBaseModel):
    auto_update_outdated_instances_root_deployment_id: Optional[str] = Field(
        default=UNSET, alias="autoUpdateOutdatedInstancesRootDeploymentId"
    )
    """The deployment ID of the root deployment that triggered this deployment."""

    auto_update_outdated_instances_deployment_ids: Optional[list[str]] = Field(
        default=UNSET, alias="autoUpdateOutdatedInstancesDeploymentIds"
    )
    """The deployment IDs of 'auto-update outdated instances' deployments triggered by this deployment."""


class RelatedDeploymentsDict(TypedDict):
    auto_update_outdated_instances_root_deployment_id: NotRequired[str]
    auto_update_outdated_instances_deployment_ids: NotRequired[list[str]]
