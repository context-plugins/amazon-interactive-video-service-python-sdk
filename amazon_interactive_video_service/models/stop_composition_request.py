from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopCompositionRequest(SdkBaseModel):
    arn: str
    """ARN of the Composition."""


class StopCompositionRequestDict(TypedDict):
    arn: str
