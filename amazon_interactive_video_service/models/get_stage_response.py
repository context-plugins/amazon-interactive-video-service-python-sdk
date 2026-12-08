from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stage import Stage, StageDict


class GetStageResponse(SdkBaseModel):
    stage: Optional[Stage] = UNSET


class GetStageResponseDict(TypedDict):
    stage: NotRequired[StageDict]
