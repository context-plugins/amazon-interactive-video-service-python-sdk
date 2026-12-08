from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .channel import Channel, ChannelDict
from .failover_slate_configuration import FailoverSlateConfiguration, FailoverSlateConfigurationDict
from .ingest_configuration import IngestConfiguration, IngestConfigurationDict
from .ingest_configurations import IngestConfigurations, IngestConfigurationsDict
from .recording_configuration import RecordingConfiguration, RecordingConfigurationDict
from .stream_event import StreamEvent, StreamEventDict


class StreamSession(SdkBaseModel):
    stream_id: Optional[str] = Field(default=UNSET, alias="streamId")
    """Unique identifier for a live or previously live stream in the specified channel."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """Time when the channel went live. This is an ISO 8601 timestamp; note that this is returned as a string."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """Time when the channel went offline. This is an ISO 8601 timestamp; note that this is returned as a string. For
    live streams, this is NULL."""

    channel: Optional[Channel] = UNSET
    ingest_configuration: Optional[IngestConfiguration] = Field(default=UNSET, alias="ingestConfiguration")
    ingest_configurations: Optional[IngestConfigurations] = Field(default=UNSET, alias="ingestConfigurations")
    recording_configuration: Optional[RecordingConfiguration] = Field(default=UNSET, alias="recordingConfiguration")
    truncated_events: Optional[list[StreamEvent]] = Field(default=UNSET, alias="truncatedEvents")
    """List of Amazon IVS events that the stream encountered. The list is sorted by most recent events and contains up
    to 500 events. For Amazon IVS events, see Using Amazon EventBridge with Amazon IVS."""

    failover_slate_configuration: Optional[FailoverSlateConfiguration] = Field(
        default=UNSET, alias="failoverSlateConfiguration"
    )


class StreamSessionDict(TypedDict):
    stream_id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    channel: NotRequired[ChannelDict]
    ingest_configuration: NotRequired[IngestConfigurationDict]
    ingest_configurations: NotRequired[IngestConfigurationsDict]
    recording_configuration: NotRequired[RecordingConfigurationDict]
    truncated_events: NotRequired[list[StreamEventDict]]
    failover_slate_configuration: NotRequired[FailoverSlateConfigurationDict]
