from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LambdaFunctionInfo(SdkBaseModel):
    function_name: Optional[str] = Field(default=UNSET, alias="functionName")
    """The name of a Lambda function."""

    function_alias: Optional[str] = Field(default=UNSET, alias="functionAlias")
    """The alias of a Lambda function. For more information, see Lambda Function Aliases in the Lambda Developer
    Guide."""

    current_version: Optional[str] = Field(default=UNSET, alias="currentVersion")
    """The version of a Lambda function that production traffic points to."""

    target_version: Optional[str] = Field(default=UNSET, alias="targetVersion")
    """The version of a Lambda function that production traffic points to after the Lambda function is deployed."""

    target_version_weight: Optional[float] = Field(default=UNSET, alias="targetVersionWeight")
    """The percentage of production traffic that the target version of a Lambda function receives."""


class LambdaFunctionInfoDict(TypedDict):
    function_name: NotRequired[str]
    function_alias: NotRequired[str]
    current_version: NotRequired[str]
    target_version: NotRequired[str]
    target_version_weight: NotRequired[float]
