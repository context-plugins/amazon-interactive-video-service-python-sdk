from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListTagsForResourceResponse(SdkBaseModel):
    tags: dict[str, str]
    """Tags attached to the resource. Array of maps, each of the form string:string (key:value)."""


class ListTagsForResourceResponseDict(TypedDict):
    tags: dict[str, str]
