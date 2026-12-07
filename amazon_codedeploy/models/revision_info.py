from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .generic_revision_info import GenericRevisionInfo, GenericRevisionInfoDict
from .revision_location import RevisionLocation, RevisionLocationDict


class RevisionInfo(SdkBaseModel):
    revision_location: Optional[RevisionLocation] = Field(default=UNSET, alias="revisionLocation")
    generic_revision_info: Optional[GenericRevisionInfo] = Field(default=UNSET, alias="genericRevisionInfo")


class RevisionInfoDict(TypedDict):
    revision_location: NotRequired[RevisionLocationDict]
    generic_revision_info: NotRequired[GenericRevisionInfoDict]
