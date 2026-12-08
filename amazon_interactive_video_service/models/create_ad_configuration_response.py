from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .ad_configuration import AdConfiguration, AdConfigurationDict


class CreateAdConfigurationResponse(SdkBaseModel):
    ad_configuration: AdConfiguration = Field(alias="adConfiguration")


class CreateAdConfigurationResponseDict(TypedDict):
    ad_configuration: AdConfigurationDict
