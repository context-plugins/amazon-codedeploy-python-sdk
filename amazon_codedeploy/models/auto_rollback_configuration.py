from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.event import EventOrStr


class AutoRollbackConfiguration(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    """Indicates whether a defined automatic rollback configuration is currently enabled."""

    events: Optional[list[EventOrStr]] = UNSET
    """The event type or types that trigger a rollback."""


class AutoRollbackConfigurationDict(TypedDict):
    enabled: NotRequired[bool]
    events: NotRequired[list[EventOrStr]]
