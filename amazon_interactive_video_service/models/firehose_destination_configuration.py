from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FirehoseDestinationConfiguration(SdkBaseModel):
    delivery_stream_name: str = Field(alias="deliveryStreamName")
    """Name of the Amazon Kinesis Firehose delivery stream where chat activity will be logged."""


class FirehoseDestinationConfigurationDict(TypedDict):
    delivery_stream_name: str
