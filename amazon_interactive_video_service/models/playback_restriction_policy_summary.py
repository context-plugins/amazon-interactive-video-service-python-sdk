from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PlaybackRestrictionPolicySummary(SdkBaseModel):
    arn: str
    """Playback-restriction-policy ARN"""

    allowed_countries: list[str] = Field(alias="allowedCountries")
    """A list of country codes that control geoblocking restriction. Allowed values are the officially assigned ISO
    3166-1 alpha-2 codes. Default: All countries (an empty array)."""

    allowed_origins: list[str] = Field(alias="allowedOrigins")
    """A list of origin sites that control CORS restriction. Allowed values are the same as valid values of the Origin
    header defined at https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Origin. Default: All origins (an empty
    array)."""

    enable_strict_origin_enforcement: Optional[bool] = Field(default=UNSET, alias="enableStrictOriginEnforcement")
    """Whether channel playback is constrained by origin site. Default: false."""

    name: Optional[str] = UNSET
    """Playback-restriction-policy name. The value does not need to be unique."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags attached to the resource. Array of 1-50 maps, each of the form string:string (key:value). See Best practices
    and strategies in Tagging Amazon Web Services Resources and Tag Editor for details, including restrictions that
    apply to tags and "Tag naming limits and requirements"; Amazon IVS has no service-specific constraints beyond what
    is documented there."""


class PlaybackRestrictionPolicySummaryDict(TypedDict):
    arn: str
    allowed_countries: list[str]
    allowed_origins: list[str]
    enable_strict_origin_enforcement: NotRequired[bool]
    name: NotRequired[str]
    tags: NotRequired[dict[str, str]]
