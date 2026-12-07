from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .app_spec_content import AppSpecContent, AppSpecContentDict
from .enums.revision_type import RevisionTypeOrStr
from .git_hub_location import GitHubLocation, GitHubLocationDict
from .raw_string import RawString, RawStringDict
from .s3_location import S3Location, S3LocationDict


class RevisionLocation(SdkBaseModel):
    revision_type: Optional[RevisionTypeOrStr] = Field(default=UNSET, alias="revisionType")
    """The type of application revision: S3: An application revision stored in Amazon S3. GitHub: An application
    revision stored in GitHub (EC2/On-premises deployments only). String: A YAML-formatted or JSON-formatted string
    (Lambda deployments only). AppSpecContent: An AppSpecContent object that contains the contents of an AppSpec file
    for an Lambda or Amazon ECS deployment. The content is formatted as JSON or YAML stored as a RawString."""

    s3_location: Optional[S3Location] = Field(default=UNSET, alias="s3Location")
    git_hub_location: Optional[GitHubLocation] = Field(default=UNSET, alias="gitHubLocation")
    string: Optional[RawString] = UNSET
    app_spec_content: Optional[AppSpecContent] = Field(default=UNSET, alias="appSpecContent")


class RevisionLocationDict(TypedDict):
    revision_type: NotRequired[RevisionTypeOrStr]
    s3_location: NotRequired[S3LocationDict]
    git_hub_location: NotRequired[GitHubLocationDict]
    string: NotRequired[RawStringDict]
    app_spec_content: NotRequired[AppSpecContentDict]
