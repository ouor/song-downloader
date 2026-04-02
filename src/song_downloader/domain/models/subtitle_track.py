from __future__ import annotations

from pydantic import BaseModel, Field


class SubtitleCue(BaseModel):
    start_seconds: float
    end_seconds: float
    text: str


class SubtitleTrack(BaseModel):
    language: str
    cues: list[SubtitleCue] = Field(default_factory=list)
