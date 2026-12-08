from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteRecordingConfigurationRequest(SdkBaseModel):
    arn: str
    """ARN of the recording configuration to be deleted."""


class DeleteRecordingConfigurationRequestDict(TypedDict):
    arn: str
