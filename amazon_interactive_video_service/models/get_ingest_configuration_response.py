from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ivsrealtime_ingest_configuration import IvsrealtimeIngestConfiguration, IvsrealtimeIngestConfigurationDict


class GetIngestConfigurationResponse(SdkBaseModel):
    ingest_configuration: Optional[IvsrealtimeIngestConfiguration] = Field(default=UNSET, alias="ingestConfiguration")


class GetIngestConfigurationResponseDict(TypedDict):
    ingest_configuration: NotRequired[IvsrealtimeIngestConfigurationDict]
