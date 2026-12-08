from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListParticipantsRequest(SdkBaseModel):
    stage_arn: str = Field(alias="stageArn")
    """Stage ARN."""

    session_id: str = Field(alias="sessionId")
    """ID of the session within the stage."""

    filter_by_user_id: Optional[str] = Field(default=UNSET, alias="filterByUserId")
    """Filters the response list to match the specified user ID. Only one of filterByUserId, filterByPublished,
    filterByState, or filterByRecordingState can be provided per request. A userId is a customer-assigned name to help
    identify the token; this can be used to link a participant to a user in the customer’s own systems."""

    filter_by_published: Optional[bool] = Field(default=UNSET, alias="filterByPublished")
    """Filters the response list to only show participants who published during the stage session. Only one of
    filterByUserId, filterByPublished, filterByState, or filterByRecordingState can be provided per request."""

    filter_by_state: Optional[str] = Field(default=UNSET, alias="filterByState")
    """Filters the response list to only show participants in the specified state. Only one of filterByUserId,
    filterByPublished, filterByState, or filterByRecordingState can be provided per request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The first participant to retrieve. This is used for pagination; see the nextToken response field."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum number of results to return. Default: 50."""

    filter_by_recording_state: Optional[str] = Field(default=UNSET, alias="filterByRecordingState")
    """Filters the response list to only show participants with the specified recording state. Only one of
    filterByUserId, filterByPublished, filterByState, or filterByRecordingState can be provided per request."""


class ListParticipantsRequestDict(TypedDict):
    stage_arn: str
    session_id: str
    filter_by_user_id: NotRequired[str]
    filter_by_published: NotRequired[bool]
    filter_by_state: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filter_by_recording_state: NotRequired[str]
