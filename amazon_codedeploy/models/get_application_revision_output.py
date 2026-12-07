from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .generic_revision_info import GenericRevisionInfo, GenericRevisionInfoDict
from .revision_location import RevisionLocation, RevisionLocationDict


class GetApplicationRevisionOutput(SdkBaseModel):
    application_name: Optional[str] = Field(default=UNSET, alias="applicationName")
    """The name of the application that corresponds to the revision."""

    revision: Optional[RevisionLocation] = UNSET
    revision_info: Optional[GenericRevisionInfo] = Field(default=UNSET, alias="revisionInfo")


class GetApplicationRevisionOutputDict(TypedDict):
    application_name: NotRequired[str]
    revision: NotRequired[RevisionLocationDict]
    revision_info: NotRequired[GenericRevisionInfoDict]
