from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdatePlaybackRestrictionPolicyRequest(SdkBaseModel):
    arn: str
    """ARN of the playback-restriction-policy to be updated."""

    allowed_countries: Optional[list[str]] = Field(default=UNSET, alias="allowedCountries")
    """A list of country codes that control geoblocking restriction. Allowed values are the officially assigned ISO
    3166-1 alpha-2 codes. Default: All countries (an empty array)."""

    allowed_origins: Optional[list[str]] = Field(default=UNSET, alias="allowedOrigins")
    """A list of origin sites that control CORS restriction. Allowed values are the same as valid values of the Origin
    header defined at https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Origin. Default: All origins (an empty
    array)."""

    enable_strict_origin_enforcement: Optional[bool] = Field(default=UNSET, alias="enableStrictOriginEnforcement")
    """Whether channel playback is constrained by origin site. Default: false."""

    name: Optional[str] = UNSET
    """Playback-restriction-policy name. The value does not need to be unique."""


class UpdatePlaybackRestrictionPolicyRequestDict(TypedDict):
    arn: str
    allowed_countries: NotRequired[list[str]]
    allowed_origins: NotRequired[list[str]]
    enable_strict_origin_enforcement: NotRequired[bool]
    name: NotRequired[str]
