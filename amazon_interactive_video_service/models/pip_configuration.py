from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.pip_behavior import PipBehaviorOrStr
from .enums.pip_position import PipPositionOrStr
from .enums.video_fill_mode_pip_configuration import VideoFillModePipConfigurationOrStr


class PipConfiguration(SdkBaseModel):
    featured_participant_attribute: Optional[str] = Field(default=UNSET, alias="featuredParticipantAttribute")
    """This attribute name identifies the featured slot. A participant with this attribute set to "true" (as a string
    value) in ParticipantTokenConfiguration is placed in the featured slot. Default: "" (no featured participant)."""

    omit_stopped_video: Optional[bool] = Field(default=UNSET, alias="omitStoppedVideo")
    """Determines whether to omit participants with stopped video in the composition. Default: false."""

    video_fill_mode: Optional[VideoFillModePipConfigurationOrStr] = Field(default=UNSET, alias="videoFillMode")
    """Defines how video content fits within the participant tile: FILL (stretched), COVER (cropped), or CONTAIN
    (letterboxed). Default: COVER."""

    grid_gap: Optional[int] = Field(default=UNSET, alias="gridGap")
    """Specifies the spacing between participant tiles in pixels. Default: 0."""

    pip_participant_attribute: Optional[str] = Field(default=UNSET, alias="pipParticipantAttribute")
    """Specifies the participant for the PiP window. A participant with this attribute set to "true" (as a string value)
    in ParticipantTokenConfiguration is placed in the PiP slot. Default: "" (no PiP participant)."""

    pip_behavior: Optional[PipBehaviorOrStr] = Field(default=UNSET, alias="pipBehavior")
    """Defines PiP behavior when all participants have left: STATIC (maintains original position/size) or DYNAMIC
    (expands to full composition). Default: STATIC."""

    pip_offset: Optional[int] = Field(default=UNSET, alias="pipOffset")
    """Sets the PiP window’s offset position in pixels from the closest edges determined by PipPosition. Default: 0."""

    pip_position: Optional[PipPositionOrStr] = Field(default=UNSET, alias="pipPosition")
    """Determines the corner position of the PiP window. Default: BOTTOM_RIGHT."""

    pip_width: Optional[int] = Field(default=UNSET, alias="pipWidth")
    """Specifies the width of the PiP window in pixels. When this is not set explicitly, pipWidth’s value will be based
    on the size of the composition and the aspect ratio of the participant’s video."""

    pip_height: Optional[int] = Field(default=UNSET, alias="pipHeight")
    """Specifies the height of the PiP window in pixels. When this is not set explicitly, pipHeight’s value will be
    based on the size of the composition and the aspect ratio of the participant’s video."""

    participant_order_attribute: Optional[str] = Field(default=UNSET, alias="participantOrderAttribute")
    """Attribute name in ParticipantTokenConfiguration identifying the participant ordering key. Participants with
    participantOrderAttribute set to "" or not specified are ordered based on their arrival time into the stage."""


class PipConfigurationDict(TypedDict):
    featured_participant_attribute: NotRequired[str]
    omit_stopped_video: NotRequired[bool]
    video_fill_mode: NotRequired[VideoFillModePipConfigurationOrStr]
    grid_gap: NotRequired[int]
    pip_participant_attribute: NotRequired[str]
    pip_behavior: NotRequired[PipBehaviorOrStr]
    pip_offset: NotRequired[int]
    pip_position: NotRequired[PipPositionOrStr]
    pip_width: NotRequired[int]
    pip_height: NotRequired[int]
    participant_order_attribute: NotRequired[str]
