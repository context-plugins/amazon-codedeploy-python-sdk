from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .revision_location import RevisionLocation, RevisionLocationDict


class BatchGetApplicationRevisionsInput(SdkBaseModel):
    application_name: str = Field(alias="applicationName")
    """The name of an CodeDeploy application about which to get revision information."""

    revisions: list[RevisionLocation]
    """An array of RevisionLocation objects that specify information to get about the application revisions, including
    type and location. The maximum number of RevisionLocation objects you can specify is 25."""


class BatchGetApplicationRevisionsInputDict(TypedDict):
    application_name: str
    revisions: list[RevisionLocationDict]
