from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RawString(SdkBaseModel):
    content: Optional[str] = UNSET
    """The YAML-formatted or JSON-formatted revision string. It includes information about which Lambda function to
    update and optional Lambda functions that validate deployment lifecycle events."""

    sha256: Optional[str] = UNSET
    """The SHA256 hash value of the revision content."""


class RawStringDict(TypedDict):
    content: NotRequired[str]
    sha256: NotRequired[str]
