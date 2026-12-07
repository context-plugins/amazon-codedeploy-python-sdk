from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_lambda_target import StatusLambdaTargetOrStr
from .lambda_function_info import LambdaFunctionInfo, LambdaFunctionInfoDict
from .lifecycle_event import LifecycleEvent, LifecycleEventDict


class LambdaTarget(SdkBaseModel):
    deployment_id: Optional[str] = Field(default=UNSET, alias="deploymentId")
    """The unique ID of a deployment."""

    target_id: Optional[str] = Field(default=UNSET, alias="targetId")
    """The unique ID of a deployment target that has a type of lambdaTarget."""

    target_arn: Optional[str] = Field(default=UNSET, alias="targetArn")
    """The Amazon Resource Name (ARN) of the target."""

    status: Optional[StatusLambdaTargetOrStr] = UNSET
    """The status an Lambda deployment's target Lambda function."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The date and time when the target Lambda function was updated by a deployment."""

    lifecycle_events: Optional[list[LifecycleEvent]] = Field(default=UNSET, alias="lifecycleEvents")
    """The lifecycle events of the deployment to this target Lambda function."""

    lambda_function_info: Optional[LambdaFunctionInfo] = Field(default=UNSET, alias="lambdaFunctionInfo")


class LambdaTargetDict(TypedDict):
    deployment_id: NotRequired[str]
    target_id: NotRequired[str]
    target_arn: NotRequired[str]
    status: NotRequired[StatusLambdaTargetOrStr]
    last_updated_at: NotRequired[RFC3339DateTime]
    lifecycle_events: NotRequired[list[LifecycleEventDict]]
    lambda_function_info: NotRequired[LambdaFunctionInfoDict]
