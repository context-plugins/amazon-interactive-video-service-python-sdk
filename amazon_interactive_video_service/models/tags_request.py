from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequest(SdkBaseModel):
    tags: dict[str, str]
    """Array of tags to be added or updated. Array of maps, each of the form string:string (key:value). See Best
    practices and strategies in Tagging Amazon Web Services Resources and Tag Editor for details, including restrictions
    that apply to tags and "Tag naming limits and requirements"; Amazon IVS has no service-specific constraints beyond
    what is documented there."""


class TagsRequestDict(TypedDict):
    tags: dict[str, str]
