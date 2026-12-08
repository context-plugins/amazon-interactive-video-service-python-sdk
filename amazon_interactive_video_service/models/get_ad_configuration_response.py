from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ad_configuration import AdConfiguration, AdConfigurationDict


class GetAdConfigurationResponse(SdkBaseModel):
    ad_configuration: Optional[AdConfiguration] = Field(default=UNSET, alias="adConfiguration")


class GetAdConfigurationResponseDict(TypedDict):
    ad_configuration: NotRequired[AdConfigurationDict]
