from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alarm import Alarm, AlarmDict


class AlarmConfiguration(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    """Indicates whether the alarm configuration is enabled."""

    ignore_poll_alarm_failure: Optional[bool] = Field(default=UNSET, alias="ignorePollAlarmFailure")
    """Indicates whether a deployment should continue if information about the current state of alarms cannot be
    retrieved from Amazon CloudWatch. The default value is false. true: The deployment proceeds even if alarm status
    information can't be retrieved from Amazon CloudWatch. false: The deployment stops if alarm status information can't
    be retrieved from Amazon CloudWatch."""

    alarms: Optional[list[Alarm]] = UNSET
    """A list of alarms configured for the deployment or deployment group. A maximum of 10 alarms can be added."""


class AlarmConfigurationDict(TypedDict):
    enabled: NotRequired[bool]
    ignore_poll_alarm_failure: NotRequired[bool]
    alarms: NotRequired[list[AlarmDict]]
