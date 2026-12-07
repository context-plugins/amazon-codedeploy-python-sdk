from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateApplicationOutput(SdkBaseModel):
    application_id: Optional[str] = Field(default=UNSET, alias="applicationId")
    """A unique application ID."""


class CreateApplicationOutputDict(TypedDict):
    application_id: NotRequired[str]
