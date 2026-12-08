from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteIngestConfigurationRequest(SdkBaseModel):
    arn: str
    """ARN of the IngestConfiguration."""

    force: Optional[bool] = UNSET
    """Optional field to force deletion of the IngestConfiguration. If this is set to true when a participant is
    actively publishing, the participant is disconnected from the stage, followed by deletion of the
    IngestConfiguration. Default: false."""


class DeleteIngestConfigurationRequestDict(TypedDict):
    arn: str
    force: NotRequired[bool]
