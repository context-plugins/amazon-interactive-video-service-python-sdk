from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListChannelsRequest(SdkBaseModel):
    filter_by_name: Optional[str] = Field(default=UNSET, alias="filterByName")
    """Filters the channel list to match the specified name."""

    filter_by_recording_configuration_arn: Optional[str] = Field(
        default=UNSET, alias="filterByRecordingConfigurationArn"
    )
    """Filters the channel list to match the specified recording-configuration ARN."""

    filter_by_playback_restriction_policy_arn: Optional[str] = Field(
        default=UNSET, alias="filterByPlaybackRestrictionPolicyArn"
    )
    """Filters the channel list to match the specified policy."""

    filter_by_ad_configuration_arn: Optional[str] = Field(default=UNSET, alias="filterByAdConfigurationArn")
    """Filters the channel list to match the specified ad configuration ARN."""

    filter_by_failover_slate_configuration_arn: Optional[str] = Field(
        default=UNSET, alias="filterByFailoverSlateConfigurationArn"
    )
    """Filters the channel list to match the specified failover-slate-configuration ARN."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The first channel to retrieve. This is used for pagination; see the nextToken response field."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum number of channels to return. Default: 100."""


class ListChannelsRequestDict(TypedDict):
    filter_by_name: NotRequired[str]
    filter_by_recording_configuration_arn: NotRequired[str]
    filter_by_playback_restriction_policy_arn: NotRequired[str]
    filter_by_ad_configuration_arn: NotRequired[str]
    filter_by_failover_slate_configuration_arn: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
