from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateIngestConfigurationRequest(SdkBaseModel):
    arn: str
    """ARN of the IngestConfiguration, for which the related stage ARN needs to be updated."""

    stage_arn: Optional[str] = Field(default=UNSET, alias="stageArn")
    """Stage ARN that needs to be updated."""

    redundant_ingest: Optional[bool] = Field(default=UNSET, alias="redundantIngest")
    """Indicates whether redundant ingest is enabled for the ingest configuration. Default: false."""


class UpdateIngestConfigurationRequestDict(TypedDict):
    arn: str
    stage_arn: NotRequired[str]
    redundant_ingest: NotRequired[bool]
