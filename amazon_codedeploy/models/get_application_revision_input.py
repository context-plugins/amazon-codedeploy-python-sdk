from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .revision_location import RevisionLocation, RevisionLocationDict


class GetApplicationRevisionInput(SdkBaseModel):
    application_name: str = Field(alias="applicationName")
    """The name of the application that corresponds to the revision."""

    revision: RevisionLocation


class GetApplicationRevisionInputDict(TypedDict):
    application_name: str
    revision: RevisionLocationDict
