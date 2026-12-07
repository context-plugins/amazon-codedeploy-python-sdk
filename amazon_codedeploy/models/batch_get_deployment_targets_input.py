from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetDeploymentTargetsInput(SdkBaseModel):
    deployment_id: str = Field(alias="deploymentId")
    """The unique ID of a deployment."""

    target_ids: list[str] = Field(alias="targetIds")
    """The unique IDs of the deployment targets. The compute platform of the deployment determines the type of the
    targets and their formats. The maximum number of deployment target IDs you can specify is 25. For deployments that
    use the EC2/On-premises compute platform, the target IDs are Amazon EC2 or on-premises instances IDs, and their
    target type is instanceTarget. For deployments that use the Lambda compute platform, the target IDs are the names of
    Lambda functions, and their target type is instanceTarget. For deployments that use the Amazon ECS compute platform,
    the target IDs are pairs of Ama"""


class BatchGetDeploymentTargetsInputDict(TypedDict):
    deployment_id: str
    target_ids: list[str]
