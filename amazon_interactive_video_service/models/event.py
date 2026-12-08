from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.error_code import ErrorCodeOrStr
from .exchanged_participant_token import ExchangedParticipantToken, ExchangedParticipantTokenDict


class Event(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the event."""

    participant_id: Optional[str] = Field(default=UNSET, alias="participantId")
    """Unique identifier for the participant who triggered the event. This is assigned by IVS."""

    event_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="eventTime")
    """ISO 8601 timestamp (returned as a string) for when the event occurred."""

    remote_participant_id: Optional[str] = Field(default=UNSET, alias="remoteParticipantId")
    """Unique identifier for the remote participant. For a subscribe event, this is the publisher. For a publish or join
    event, this is null. This is assigned by IVS."""

    error_code: Optional[ErrorCodeOrStr] = Field(default=UNSET, alias="errorCode")
    """If the event is an error event, the error code is provided to give insight into the specific error that occurred.
    If the event is not an error event, this field is null. B_FRAME_PRESENT — The participant's stream includes
    B-frames. For details, see IVS RTMP Publishing. BITRATE_EXCEEDED — The participant exceeded the maximum supported
    bitrate. For details, see Service Quotas. INSUFFICIENT_CAPABILITIES — The participant tried to take an action that
    the participant’s token is not allowed to do. For details on participant capabilities, see the capabilities field in
    CreateParticipantToken. INTERNAL"""

    destination_stage_arn: Optional[str] = Field(default=UNSET, alias="destinationStageArn")
    """ARN of the stage where the participant is replicated. Applicable only if the event name is REPLICATION_STARTED or
    REPLICATION_STOPPED."""

    destination_session_id: Optional[str] = Field(default=UNSET, alias="destinationSessionId")
    """ID of the session within the destination stage. Applicable only if the event name is REPLICATION_STARTED or
    REPLICATION_STOPPED."""

    replica: Optional[bool] = UNSET
    """If true, this indicates the participantId is a replicated participant. If this is a subscribe event, then this
    flag refers to remoteParticipantId. Default: false."""

    previous_token: Optional[ExchangedParticipantToken] = Field(default=UNSET, alias="previousToken")
    new_token: Optional[ExchangedParticipantToken] = Field(default=UNSET, alias="newToken")


class EventDict(TypedDict):
    name: NotRequired[str]
    participant_id: NotRequired[str]
    event_time: NotRequired[RFC3339DateTime]
    remote_participant_id: NotRequired[str]
    error_code: NotRequired[ErrorCodeOrStr]
    destination_stage_arn: NotRequired[str]
    destination_session_id: NotRequired[str]
    replica: NotRequired[bool]
    previous_token: NotRequired[ExchangedParticipantTokenDict]
    new_token: NotRequired[ExchangedParticipantTokenDict]
