from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetIngestConfigurationRequest(SdkBaseModel):
    arn: str
    """ARN of the ingest for which the information is to be retrieved."""


class GetIngestConfigurationRequestDict(TypedDict):
    arn: str
