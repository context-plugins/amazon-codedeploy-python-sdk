from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class TimeRange(SdkBaseModel):
    start: Optional[RFC3339DateTime] = UNSET
    """The start time of the time range. Specify null to leave the start time open-ended."""

    end: Optional[RFC3339DateTime] = UNSET
    """The end time of the time range. Specify null to leave the end time open-ended."""


class TimeRangeDict(TypedDict):
    start: NotRequired[RFC3339DateTime]
    end: NotRequired[RFC3339DateTime]
