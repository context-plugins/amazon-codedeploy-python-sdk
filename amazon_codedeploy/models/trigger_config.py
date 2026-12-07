from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trigger_event import TriggerEventOrStr


class TriggerConfig(SdkBaseModel):
    trigger_name: Optional[str] = Field(default=UNSET, alias="triggerName")
    """The name of the notification trigger."""

    trigger_target_arn: Optional[str] = Field(default=UNSET, alias="triggerTargetArn")
    """The Amazon Resource Name (ARN) of the Amazon Simple Notification Service topic through which notifications about
    deployment or instance events are sent."""

    trigger_events: Optional[list[TriggerEventOrStr]] = Field(default=UNSET, alias="triggerEvents")
    """The event type or types for which notifications are triggered."""


class TriggerConfigDict(TypedDict):
    trigger_name: NotRequired[str]
    trigger_target_arn: NotRequired[str]
    trigger_events: NotRequired[list[TriggerEventOrStr]]
