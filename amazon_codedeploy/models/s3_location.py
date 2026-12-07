from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.bundle_type import BundleTypeOrStr


class S3Location(SdkBaseModel):
    bucket: Optional[str] = UNSET
    """The name of the Amazon S3 bucket where the application revision is stored."""

    key: Optional[str] = UNSET
    """The name of the Amazon S3 object that represents the bundled artifacts for the application revision."""

    bundle_type: Optional[BundleTypeOrStr] = Field(default=UNSET, alias="bundleType")
    """The file type of the application revision. Must be one of the following: tar: A tar archive file. tgz: A
    compressed tar archive file. zip: A zip archive file. YAML: A YAML-formatted file. JSON: A JSON-formatted file."""

    version: Optional[str] = UNSET
    """A specific version of the Amazon S3 object that represents the bundled artifacts for the application revision. If
    the version is not specified, the system uses the most recent version by default."""

    e_tag: Optional[str] = Field(default=UNSET, alias="eTag")
    """The ETag of the Amazon S3 object that represents the bundled artifacts for the application revision. If the ETag
    is not specified as an input parameter, ETag validation of the object is skipped."""


class S3LocationDict(TypedDict):
    bucket: NotRequired[str]
    key: NotRequired[str]
    bundle_type: NotRequired[BundleTypeOrStr]
    version: NotRequired[str]
    e_tag: NotRequired[str]
