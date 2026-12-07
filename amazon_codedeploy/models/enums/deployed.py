from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Deployed(str, Enum):
    """Whether to list revisions based on whether the revision is the target revision of a deployment group: include:
    List revisions that are target revisions of a deployment group. exclude: Do not list revisions that are target
    revisions of a deployment group. ignore: List all revisions."""

    INCLUDE = "include"
    EXCLUDE = "exclude"
    IGNORE = "ignore"

    __str__ = str.__str__


DeployedOrStr: TypeAlias = Annotated[Deployed | str, open_enum_validator(Deployed)]
