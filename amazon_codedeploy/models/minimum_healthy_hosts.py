from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_minimum_healthy_hosts import TypeMinimumHealthyHostsOrStr


class MinimumHealthyHosts(SdkBaseModel):
    type_: Optional[TypeMinimumHealthyHostsOrStr] = Field(default=UNSET, alias="type")
    """The minimum healthy instance type: HOST_COUNT: The minimum number of healthy instances as an absolute value.
    FLEET_PERCENT: The minimum number of healthy instances as a percentage of the total number of instances in the
    deployment. In an example of nine instances, if a HOST_COUNT of six is specified, deploy to up to three instances at
    a time. The deployment is successful if six or more instances are deployed to successfully. Otherwise, the
    deployment fails. If a FLEET_PERCENT of 40 is specified, deploy to up to five instances at a time. The deployment is
    successful if four or more instances ar"""

    value: Optional[int] = UNSET
    """The minimum healthy instance value."""


class MinimumHealthyHostsDict(TypedDict):
    type_: NotRequired[TypeMinimumHealthyHostsOrStr]
    value: NotRequired[int]
