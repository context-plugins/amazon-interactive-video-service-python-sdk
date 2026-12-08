from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetStageSessionRequest(SdkBaseModel):
    stage_arn: str = Field(alias="stageArn")
    """ARN of the stage for which the information is to be retrieved."""

    session_id: str = Field(alias="sessionId")
    """ID of a session within the stage."""


class GetStageSessionRequestDict(TypedDict):
    stage_arn: str
    session_id: str
