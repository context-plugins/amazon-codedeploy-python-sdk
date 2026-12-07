from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .revision_location import RevisionLocation, RevisionLocationDict


class RegisterApplicationRevisionInput(SdkBaseModel):
    application_name: str = Field(alias="applicationName")
    """The name of an CodeDeploy application associated with the user or Amazon Web Services account."""

    description: Optional[str] = UNSET
    """A comment about the revision."""

    revision: RevisionLocation


class RegisterApplicationRevisionInputDict(TypedDict):
    application_name: str
    description: NotRequired[str]
    revision: RevisionLocationDict
