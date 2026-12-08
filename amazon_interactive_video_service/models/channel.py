from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.preset import PresetOrStr
from .enums.type import TypeOrStr
from .multitrack_input_configuration import MultitrackInputConfiguration, MultitrackInputConfigurationDict
from .srt import Srt, SrtDict


class Channel(SdkBaseModel):
    arn: Optional[str] = UNSET
    """Channel ARN."""

    name: Optional[str] = UNSET
    """Channel name."""

    latency_mode: Optional[str] = Field(default=UNSET, alias="latencyMode")
    """Channel latency mode. Use NORMAL to broadcast and deliver live video up to Full HD. Use LOW for near-real-time
    interaction with viewers. Default: LOW."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """Channel type, which determines the allowable resolution and bitrate. If you exceed the allowable input resolution
    or bitrate, the stream probably will disconnect immediately. Default: STANDARD. For details, see Channel Types."""

    recording_configuration_arn: Optional[str] = Field(default=UNSET, alias="recordingConfigurationArn")
    """Recording-configuration ARN. A valid ARN value here both specifies the ARN and enables recording. Default: ""
    (empty string, recording is disabled)."""

    ingest_endpoint: Optional[str] = Field(default=UNSET, alias="ingestEndpoint")
    """Channel ingest endpoint, part of the definition of an ingest server, used when you set up streaming software."""

    playback_url: Optional[str] = Field(default=UNSET, alias="playbackUrl")
    """Channel playback URL."""

    authorized: Optional[bool] = UNSET
    """Whether the channel is private (enabled for playback authorization). Default: false."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of 1-50 maps, each of the form string:string (key:value). See Best practices
    and strategies in Tagging Amazon Web Services Resources and Tag Editor for details, including restrictions that
    apply to tags and "Tag naming limits and requirements"; Amazon IVS has no service-specific constraints beyond what
    is documented there."""

    insecure_ingest: Optional[bool] = Field(default=UNSET, alias="insecureIngest")
    """Whether the channel allows insecure RTMP ingest. Default: false."""

    preset: Optional[PresetOrStr] = UNSET
    """Optional transcode preset for the channel. This is selectable only for ADVANCED_HD and ADVANCED_SD channel types.
    For those channel types, the default preset is HIGHER_BANDWIDTH_DELIVERY. For other channel types (BASIC and
    STANDARD), preset is the empty string ("")."""

    srt: Optional[Srt] = UNSET
    playback_restriction_policy_arn: Optional[str] = Field(default=UNSET, alias="playbackRestrictionPolicyArn")
    """Playback-restriction-policy ARN. A valid ARN value here both specifies the ARN and enables playback restriction.
    Default: "" (empty string, no playback restriction policy is applied)."""

    multitrack_input_configuration: Optional[MultitrackInputConfiguration] = Field(
        default=UNSET, alias="multitrackInputConfiguration"
    )
    container_format: Optional[str] = Field(default=UNSET, alias="containerFormat")
    """Indicates which content-packaging format is used (MPEG-TS or fMP4). If multitrackInputConfiguration is specified
    and enabled is true, then containerFormat is required and must be set to FRAGMENTED_MP4. Otherwise, containerFormat
    may be set to TS or FRAGMENTED_MP4. Default: TS."""

    ad_configuration_arn: Optional[str] = Field(default=UNSET, alias="adConfigurationArn")
    """ARN of the ad configuration associated with the channel."""

    failover_slate_configuration_arn: Optional[str] = Field(default=UNSET, alias="failoverSlateConfigurationArn")
    """Failover-slate-configuration ARN. A valid ARN value here both specifies the ARN and enables failover slate.
    Default: "" (empty string, no failover slate configuration is applied)."""


class ChannelDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    latency_mode: NotRequired[str]
    type_: NotRequired[TypeOrStr]
    recording_configuration_arn: NotRequired[str]
    ingest_endpoint: NotRequired[str]
    playback_url: NotRequired[str]
    authorized: NotRequired[bool]
    tags: NotRequired[dict[str, str]]
    insecure_ingest: NotRequired[bool]
    preset: NotRequired[PresetOrStr]
    srt: NotRequired[SrtDict]
    playback_restriction_policy_arn: NotRequired[str]
    multitrack_input_configuration: NotRequired[MultitrackInputConfigurationDict]
    container_format: NotRequired[str]
    ad_configuration_arn: NotRequired[str]
    failover_slate_configuration_arn: NotRequired[str]
