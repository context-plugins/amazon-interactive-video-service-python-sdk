from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetStageRequest(SdkBaseModel):
    arn: str
    """ARN of the stage for which the information is to be retrieved."""


class GetStageRequestDict(TypedDict):
    arn: str
