from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .revision_info import RevisionInfo, RevisionInfoDict


class BatchGetApplicationRevisionsOutput(SdkBaseModel):
    application_name: Optional[str] = Field(default=UNSET, alias="applicationName")
    """The name of the application that corresponds to the revisions."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """Information about errors that might have occurred during the API call."""

    revisions: Optional[list[RevisionInfo]] = UNSET
    """Additional information about the revisions, including the type and location."""


class BatchGetApplicationRevisionsOutputDict(TypedDict):
    application_name: NotRequired[str]
    error_message: NotRequired[str]
    revisions: NotRequired[list[RevisionInfoDict]]
