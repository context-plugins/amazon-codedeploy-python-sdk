from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_info import ApplicationInfo, ApplicationInfoDict


class GetApplicationOutput(SdkBaseModel):
    application: Optional[ApplicationInfo] = UNSET


class GetApplicationOutputDict(TypedDict):
    application: NotRequired[ApplicationInfoDict]
