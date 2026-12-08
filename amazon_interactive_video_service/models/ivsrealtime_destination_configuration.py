from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .channel_destination_configuration import ChannelDestinationConfiguration, ChannelDestinationConfigurationDict
from .ivsrealtime_s3_destination_configuration import (
    IvsrealtimeS3DestinationConfiguration,
    IvsrealtimeS3DestinationConfigurationDict,
)


class IvsrealtimeDestinationConfiguration(SdkBaseModel):
    name: Optional[str] = UNSET
    """Name that can be specified to help identify the destination."""

    channel: Optional[ChannelDestinationConfiguration] = UNSET
    s3: Optional[IvsrealtimeS3DestinationConfiguration] = UNSET


class IvsrealtimeDestinationConfigurationDict(TypedDict):
    name: NotRequired[str]
    channel: NotRequired[ChannelDestinationConfigurationDict]
    s3: NotRequired[IvsrealtimeS3DestinationConfigurationDict]
