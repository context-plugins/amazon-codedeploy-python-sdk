from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteApplicationInput(SdkBaseModel):
    application_name: str = Field(alias="applicationName")
    """The name of an CodeDeploy application associated with the user or Amazon Web Services account."""


class DeleteApplicationInputDict(TypedDict):
    application_name: str
