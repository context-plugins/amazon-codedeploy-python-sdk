from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Alarm(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the alarm. Maximum length is 255 characters. Each alarm name can be used only once in a list of
    alarms."""


class AlarmDict(TypedDict):
    name: NotRequired[str]
