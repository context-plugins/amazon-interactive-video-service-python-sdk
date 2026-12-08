from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLoggingConfigurationRequest(SdkBaseModel):
    identifier: str
    """Identifier of the logging configuration to be deleted."""


class DeleteLoggingConfigurationRequestDict(TypedDict):
    identifier: str
