from pydantic import BaseModel, HttpUrl


class ShortenIn(BaseModel):
    url: HttpUrl


class ShortenOut(BaseModel):
    short_id: str
    short_url: str
    full_url: str


class StatsOut(BaseModel):
    short_id: str
    full_url: str
