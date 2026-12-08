from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_start_viewer_session_revocation_viewer_session import (
    BatchStartViewerSessionRevocationViewerSession,
    BatchStartViewerSessionRevocationViewerSessionDict,
)


class BatchStartViewerSessionRevocationRequest(SdkBaseModel):
    viewer_sessions: list[BatchStartViewerSessionRevocationViewerSession] = Field(alias="viewerSessions")
    """Array of viewer sessions, one per channel-ARN and viewer-ID pair."""


class BatchStartViewerSessionRevocationRequestDict(TypedDict):
    viewer_sessions: list[BatchStartViewerSessionRevocationViewerSessionDict]
