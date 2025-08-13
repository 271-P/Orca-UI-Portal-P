from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Text, Numeric, Boolean
from app.db.base import Base

class Candidate(Base):
    __tablename__ = "candidates"

    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(200), index=True)
    email: Mapped[str | None] = mapped_column(String(255), index=True)
    phone_number: Mapped[str | None] = mapped_column(String(40))
    current_location: Mapped[str | None] = mapped_column(String(150))
    total_experience: Mapped[float | None] = mapped_column(Numeric(4, 1))
    preferred_role: Mapped[str | None] = mapped_column(String(150))
    qualification: Mapped[str | None] = mapped_column(String(200))
    resume_link: Mapped[str | None] = mapped_column(String(1024))  # uploaded resume file/url
    parsed_resume_text: Mapped[str | None] = mapped_column(Text())  # parsed resume text
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)
