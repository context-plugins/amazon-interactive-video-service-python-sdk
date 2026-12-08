from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RedundantIngestCredential(SdkBaseModel):
    participant_id: Optional[str] = Field(default=UNSET, alias="participantId")
    """ID of the participant within the stage."""

    stream_key: Optional[str] = Field(default=UNSET, alias="streamKey")
    """Ingest-key value."""


class RedundantIngestCredentialDict(TypedDict):
    participant_id: NotRequired[str]
    stream_key: NotRequired[str]
