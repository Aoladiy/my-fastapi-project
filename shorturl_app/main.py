import os
import secrets
import string
from contextlib import asynccontextmanager
from typing import Optional

from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from models import ShortURL
from schemas import ShortenIn, ShortenOut, StatsOut


def get_entity_or_404(
        db: Session,
        short_id: str,
) -> ShortURL:
    entity: Optional[ShortURL] = (
        db.query(ShortURL)
        .filter(ShortURL.short_id == short_id)
        .first()
    )
    if entity is None:
        raise HTTPException(status_code=404, detail="Short URL not found")
    return entity


APP_DATA_DIR = os.getenv("DATA_DIR", "/app/data")
SHORT_URL_LENGTH = 6


def generate_short_id(length: int = 6) -> str:
    alphabet = string.ascii_letters + string.digits
    return "".join(secrets.choice(alphabet) for _ in range(length))


def build_short_url(request: Request, short_id: str) -> str:
    return str(request.base_url).rstrip("/") + "/" + short_id


@asynccontextmanager
async def lifespan(app: FastAPI):
    os.makedirs(APP_DATA_DIR, exist_ok=True)
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Short URL Service", lifespan=lifespan)


@app.post("/shorten", response_model=ShortenOut)
def shorten(payload: ShortenIn, request: Request, db: Session = Depends(get_db)):
    for _ in range(10):
        sid = generate_short_id(SHORT_URL_LENGTH)
        exists = db.query(ShortURL).filter(ShortURL.short_id == sid).first()
        if not exists:
            entity = ShortURL(short_id=sid, full_url=str(payload.url))
            db.add(entity)
            db.commit()
            db.refresh(entity)

            return ShortenOut(
                short_id=entity.short_id,
                short_url=build_short_url(request, entity.short_id),
                full_url=entity.full_url,
            )

    raise HTTPException(status_code=500, detail="Failed to generate unique short_id")


@app.get("/{short_id}")
def redirect(short_id: str, db: Session = Depends(get_db)):
    entity = get_entity_or_404(db, short_id)
    return RedirectResponse(url=entity.full_url, status_code=307)


@app.get("/stats/{short_id}", response_model=StatsOut)
def stats(short_id: str, db: Session = Depends(get_db)):
    entity = get_entity_or_404(db, short_id)
    return StatsOut(short_id=entity.short_id, full_url=entity.full_url)
