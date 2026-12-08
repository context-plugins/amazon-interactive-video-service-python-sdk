from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteStageRequest(SdkBaseModel):
    arn: str
    """ARN of the stage to be deleted."""


class DeleteStageRequestDict(TypedDict):
    arn: str
