from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .participant_replica import ParticipantReplica, ParticipantReplicaDict


class ListParticipantReplicasResponse(SdkBaseModel):
    replicas: list[ParticipantReplica]
    """List of all participant replicas."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more participants than maxResults, use nextToken in the request to get the next set."""


class ListParticipantReplicasResponseDict(TypedDict):
    replicas: list[ParticipantReplicaDict]
    next_token: NotRequired[str]
