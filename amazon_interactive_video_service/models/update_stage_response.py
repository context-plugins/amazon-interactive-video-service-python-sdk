from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stage import Stage, StageDict


class UpdateStageResponse(SdkBaseModel):
    stage: Optional[Stage] = UNSET


class UpdateStageResponseDict(TypedDict):
    stage: NotRequired[StageDict]
