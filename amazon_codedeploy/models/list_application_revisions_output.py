from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .revision_location import RevisionLocation, RevisionLocationDict


class ListApplicationRevisionsOutput(SdkBaseModel):
    revisions: Optional[list[RevisionLocation]] = UNSET
    """A list of locations that contain the matching revisions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent list
    application revisions call to return the next set of application revisions in the list."""


class ListApplicationRevisionsOutputDict(TypedDict):
    revisions: NotRequired[list[RevisionLocationDict]]
    next_token: NotRequired[str]
