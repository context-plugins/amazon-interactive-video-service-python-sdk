from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetLoggingConfigurationRequest(SdkBaseModel):
    identifier: str
    """Identifier of the logging configuration to be retrieved."""


class GetLoggingConfigurationRequestDict(TypedDict):
    identifier: str
