from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteResourcesByExternalIdInput(SdkBaseModel):
    external_id: Optional[str] = Field(default=UNSET, alias="externalId")
    """The unique ID of an external resource (for example, a CloudFormation stack ID) that is linked to one or more
    CodeDeploy resources."""


class DeleteResourcesByExternalIdInputDict(TypedDict):
    external_id: NotRequired[str]
