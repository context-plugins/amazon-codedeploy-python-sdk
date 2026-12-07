from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RegistrationStatus(str, Enum):
    """The registration status of the on-premises instances: Deregistered: Include deregistered on-premises instances in
    the resulting list. Registered: Include registered on-premises instances in the resulting list."""

    REGISTERED = "Registered"
    DEREGISTERED = "Deregistered"

    __str__ = str.__str__


RegistrationStatusOrStr: TypeAlias = Annotated[RegistrationStatus | str, open_enum_validator(RegistrationStatus)]
