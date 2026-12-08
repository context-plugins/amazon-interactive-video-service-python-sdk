from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_detail import S3Detail, S3DetailDict


class DestinationDetail(SdkBaseModel):
    s3: Optional[S3Detail] = UNSET


class DestinationDetailDict(TypedDict):
    s3: NotRequired[S3DetailDict]
