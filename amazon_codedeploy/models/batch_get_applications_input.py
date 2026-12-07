from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetApplicationsInput(SdkBaseModel):
    application_names: list[str] = Field(alias="applicationNames")
    """A list of application names separated by spaces. The maximum number of application names you can specify is
    100."""


class BatchGetApplicationsInputDict(TypedDict):
    application_names: list[str]
