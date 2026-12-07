from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeregisterOnPremisesInstanceInput(SdkBaseModel):
    instance_name: str = Field(alias="instanceName")
    """The name of the on-premises instance to deregister."""


class DeregisterOnPremisesInstanceInputDict(TypedDict):
    instance_name: str
