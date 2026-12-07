from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RevisionType(str, Enum):
    """The type of application revision: S3: An application revision stored in Amazon S3. GitHub: An application
    revision stored in GitHub (EC2/On-premises deployments only). String: A YAML-formatted or JSON-formatted string
    (Lambda deployments only). AppSpecContent: An AppSpecContent object that contains the contents of an AppSpec file
    for an Lambda or Amazon ECS deployment. The content is formatted as JSON or YAML stored as a RawString."""

    S3 = "S3"
    GIT_HUB = "GitHub"
    STRING = "String"
    APP_SPEC_CONTENT = "AppSpecContent"

    __str__ = str.__str__


RevisionTypeOrStr: TypeAlias = Annotated[RevisionType | str, open_enum_validator(RevisionType)]
