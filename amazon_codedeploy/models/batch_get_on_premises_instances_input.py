from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetOnPremisesInstancesInput(SdkBaseModel):
    instance_names: list[str] = Field(alias="instanceNames")
    """The names of the on-premises instances about which to get information. The maximum number of instance names you
    can specify is 25."""


class BatchGetOnPremisesInstancesInputDict(TypedDict):
    instance_names: list[str]
