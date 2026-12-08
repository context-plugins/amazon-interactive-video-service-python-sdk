from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stage_session import StageSession, StageSessionDict


class GetStageSessionResponse(SdkBaseModel):
    stage_session: Optional[StageSession] = Field(default=UNSET, alias="stageSession")


class GetStageSessionResponseDict(TypedDict):
    stage_session: NotRequired[StageSessionDict]
