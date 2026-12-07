from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateApplicationInput(SdkBaseModel):
    application_name: Optional[str] = Field(default=UNSET, alias="applicationName")
    """The current name of the application you want to change."""

    new_application_name: Optional[str] = Field(default=UNSET, alias="newApplicationName")
    """The new name to give the application."""


class UpdateApplicationInputDict(TypedDict):
    application_name: NotRequired[str]
    new_application_name: NotRequired[str]
