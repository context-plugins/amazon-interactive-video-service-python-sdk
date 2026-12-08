from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetRecordingConfigurationRequest(SdkBaseModel):
    arn: str
    """ARN of the recording configuration to be retrieved."""


class GetRecordingConfigurationRequestDict(TypedDict):
    arn: str
