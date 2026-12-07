from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.deployed import DeployedOrStr
from .enums.sort_by import SortByOrStr
from .enums.sort_order import SortOrderOrStr


class ListApplicationRevisionsInput(SdkBaseModel):
    application_name: str = Field(alias="applicationName")
    """The name of an CodeDeploy application associated with the user or Amazon Web Services account."""

    sort_by: Optional[SortByOrStr] = Field(default=UNSET, alias="sortBy")
    """The column name to use to sort the list results: registerTime: Sort by the time the revisions were registered
    with CodeDeploy. firstUsedTime: Sort by the time the revisions were first used in a deployment. lastUsedTime: Sort
    by the time the revisions were last used in a deployment. If not specified or set to null, the results are returned
    in an arbitrary order."""

    sort_order: Optional[SortOrderOrStr] = Field(default=UNSET, alias="sortOrder")
    """The order in which to sort the list results: ascending: ascending order. descending: descending order. If not
    specified, the results are sorted in ascending order. If set to null, the results are sorted in an arbitrary
    order."""

    s3_bucket: Optional[str] = Field(default=UNSET, alias="s3Bucket")
    """An Amazon S3 bucket name to limit the search for revisions. If set to null, all of the user's buckets are
    searched."""

    s3_key_prefix: Optional[str] = Field(default=UNSET, alias="s3KeyPrefix")
    """A key prefix for the set of Amazon S3 objects to limit the search for revisions."""

    deployed: Optional[DeployedOrStr] = UNSET
    """Whether to list revisions based on whether the revision is the target revision of a deployment group: include:
    List revisions that are target revisions of a deployment group. exclude: Do not list revisions that are target
    revisions of a deployment group. ignore: List all revisions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier returned from the previous ListApplicationRevisions call. It can be used to return the next set of
    applications in the list."""


class ListApplicationRevisionsInputDict(TypedDict):
    application_name: str
    sort_by: NotRequired[SortByOrStr]
    sort_order: NotRequired[SortOrderOrStr]
    s3_bucket: NotRequired[str]
    s3_key_prefix: NotRequired[str]
    deployed: NotRequired[DeployedOrStr]
    next_token: NotRequired[str]
