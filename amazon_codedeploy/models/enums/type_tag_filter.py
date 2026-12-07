from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeTagFilter(str, Enum):
    """The on-premises instance tag filter type: KEY_ONLY: Key only. VALUE_ONLY: Value only. KEY_AND_VALUE: Key and
    value."""

    KEY_ONLY = "KEY_ONLY"
    VALUE_ONLY = "VALUE_ONLY"
    KEY_AND_VALUE = "KEY_AND_VALUE"

    __str__ = str.__str__


TypeTagFilterOrStr: TypeAlias = Annotated[TypeTagFilter | str, open_enum_validator(TypeTagFilter)]
