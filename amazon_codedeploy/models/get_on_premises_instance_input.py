from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetOnPremisesInstanceInput(SdkBaseModel):
    instance_name: str = Field(alias="instanceName")
    """The name of the on-premises instance about which to get information."""


class GetOnPremisesInstanceInputDict(TypedDict):
    instance_name: str
