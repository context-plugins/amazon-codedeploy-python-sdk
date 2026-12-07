from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BundleType(str, Enum):
    """The file type of the application revision. Must be one of the following: tar: A tar archive file. tgz: A
    compressed tar archive file. zip: A zip archive file. YAML: A YAML-formatted file. JSON: A JSON-formatted file."""

    TAR = "tar"
    TGZ = "tgz"
    ZIP = "zip"
    YAML = "YAML"
    JSON = "JSON"

    __str__ = str.__str__


BundleTypeOrStr: TypeAlias = Annotated[BundleType | str, open_enum_validator(BundleType)]
