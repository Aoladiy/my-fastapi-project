from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class ShortURL(Base):
    __tablename__ = "short_urls"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    short_id: Mapped[str] = mapped_column(String(32), unique=True, index=True, nullable=False)
    full_url: Mapped[str] = mapped_column(String(2048), nullable=False)
