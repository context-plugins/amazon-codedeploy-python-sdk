from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCode(str, Enum):
    """The associated error code: Success: The specified script ran. ScriptMissing: The specified script was not found
    in the specified location. ScriptNotExecutable: The specified script is not a recognized executable file type.
    ScriptTimedOut: The specified script did not finish running in the specified time period. ScriptFailed: The
    specified script failed to run as expected. UnknownError: The specified script did not run for an unknown reason."""

    SUCCESS = "Success"
    SCRIPT_MISSING = "ScriptMissing"
    SCRIPT_NOT_EXECUTABLE = "ScriptNotExecutable"
    SCRIPT_TIMED_OUT = "ScriptTimedOut"
    SCRIPT_FAILED = "ScriptFailed"
    UNKNOWN_ERROR = "UnknownError"

    __str__ = str.__str__


ErrorCodeOrStr: TypeAlias = Annotated[ErrorCode | str, open_enum_validator(ErrorCode)]
