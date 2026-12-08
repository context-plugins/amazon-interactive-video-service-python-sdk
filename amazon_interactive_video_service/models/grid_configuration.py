from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.video_aspect_ratio import VideoAspectRatioOrStr
from .enums.video_fill_mode import VideoFillModeOrStr


class GridConfiguration(SdkBaseModel):
    featured_participant_attribute: Optional[str] = Field(default=UNSET, alias="featuredParticipantAttribute")
    """This attribute name identifies the featured slot. A participant with this attribute set to "true" (as a string
    value) in ParticipantTokenConfiguration is placed in the featured slot. Default: "" (no featured participant)."""

    omit_stopped_video: Optional[bool] = Field(default=UNSET, alias="omitStoppedVideo")
    """Determines whether to omit participants with stopped video in the composition. Default: false."""

    video_aspect_ratio: Optional[VideoAspectRatioOrStr] = Field(default=UNSET, alias="videoAspectRatio")
    """Sets the non-featured participant display mode, to control the aspect ratio of video tiles. VIDEO is 16:9, SQUARE
    is 1:1, and PORTRAIT is 3:4. Default: VIDEO."""

    video_fill_mode: Optional[VideoFillModeOrStr] = Field(default=UNSET, alias="videoFillMode")
    """Defines how video content fits within the participant tile: FILL (stretched), COVER (cropped), or CONTAIN
    (letterboxed). When not set, videoFillMode defaults to COVER fill mode for participants in the grid and to CONTAIN
    fill mode for featured participants."""

    grid_gap: Optional[int] = Field(default=UNSET, alias="gridGap")
    """Specifies the spacing between participant tiles in pixels. Default: 2."""

    participant_order_attribute: Optional[str] = Field(default=UNSET, alias="participantOrderAttribute")
    """Attribute name in ParticipantTokenConfiguration identifying the participant ordering key. Participants with
    participantOrderAttribute set to "" or not specified are ordered based on their arrival time into the stage."""


class GridConfigurationDict(TypedDict):
    featured_participant_attribute: NotRequired[str]
    omit_stopped_video: NotRequired[bool]
    video_aspect_ratio: NotRequired[VideoAspectRatioOrStr]
    video_fill_mode: NotRequired[VideoFillModeOrStr]
    grid_gap: NotRequired[int]
    participant_order_attribute: NotRequired[str]
