from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class TrackBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    artist: str = Field(min_length=1, max_length=255)
    genre: str = Field(min_length=1, max_length=100)
    bpm: int = Field(ge=0, le=400, strict=True)
    bpm_end: int | None = Field(default=None, ge=0, le=400, strict=True)
    key: str = Field(max_length=100)
    status: str = Field(max_length=100)

    @model_validator(mode="after")
    def ascending_bpm_range(self):
        if self.bpm_end is not None and (self.bpm <= 0 or self.bpm_end <= self.bpm):
            raise ValueError("BPM-Bereich benötigt einen positiven Start und ein grösseres Ende")
        return self


    @field_validator("title", "artist", "genre")
    @classmethod
    def not_blank(cls, value):
        value = value.strip()
        if not value:
            raise ValueError("Darf nicht leer sein")
        return value


class TrackCreate(TrackBase):
    pass


class TrackResponse(TrackBase):
    id: int

    audio_file: str | None = None
    model_config = ConfigDict(from_attributes=True)
