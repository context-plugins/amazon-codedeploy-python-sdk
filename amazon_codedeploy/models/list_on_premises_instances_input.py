from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.registration_status import RegistrationStatusOrStr
from .tag_filter import TagFilter, TagFilterDict


class ListOnPremisesInstancesInput(SdkBaseModel):
    registration_status: Optional[RegistrationStatusOrStr] = Field(default=UNSET, alias="registrationStatus")
    """The registration status of the on-premises instances: Deregistered: Include deregistered on-premises instances in
    the resulting list. Registered: Include registered on-premises instances in the resulting list."""

    tag_filters: Optional[list[TagFilter]] = Field(default=UNSET, alias="tagFilters")
    """The on-premises instance tags that are used to restrict the on-premises instance names returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier returned from the previous list on-premises instances call. It can be used to return the next set
    of on-premises instances in the list."""


class ListOnPremisesInstancesInputDict(TypedDict):
    registration_status: NotRequired[RegistrationStatusOrStr]
    tag_filters: NotRequired[list[TagFilterDict]]
    next_token: NotRequired[str]
