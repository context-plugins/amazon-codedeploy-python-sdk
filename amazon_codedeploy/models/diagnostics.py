from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code import ErrorCodeOrStr


class Diagnostics(SdkBaseModel):
    error_code: Optional[ErrorCodeOrStr] = Field(default=UNSET, alias="errorCode")
    """The associated error code: Success: The specified script ran. ScriptMissing: The specified script was not found
    in the specified location. ScriptNotExecutable: The specified script is not a recognized executable file type.
    ScriptTimedOut: The specified script did not finish running in the specified time period. ScriptFailed: The
    specified script failed to run as expected. UnknownError: The specified script did not run for an unknown reason."""

    script_name: Optional[str] = Field(default=UNSET, alias="scriptName")
    """The name of the script."""

    message: Optional[str] = UNSET
    """The message associated with the error."""

    log_tail: Optional[str] = Field(default=UNSET, alias="logTail")
    """The last portion of the diagnostic log. If available, CodeDeploy returns up to the last 4 KB of the diagnostic
    log."""


class DiagnosticsDict(TypedDict):
    error_code: NotRequired[ErrorCodeOrStr]
    script_name: NotRequired[str]
    message: NotRequired[str]
    log_tail: NotRequired[str]
