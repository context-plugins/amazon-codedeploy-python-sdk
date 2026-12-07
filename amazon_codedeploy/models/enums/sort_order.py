from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortOrder(str, Enum):
    """The order in which to sort the list results: ascending: ascending order. descending: descending order. If not
    specified, the results are sorted in ascending order. If set to null, the results are sorted in an arbitrary
    order."""

    ASCENDING = "ascending"
    DESCENDING = "descending"

    __str__ = str.__str__


SortOrderOrStr: TypeAlias = Annotated[SortOrder | str, open_enum_validator(SortOrder)]
