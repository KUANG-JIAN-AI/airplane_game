from zoneinfo import ZoneInfo
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from . import db


class Games(db.Model):
    __tablename__ = "games"
    id = db.Column(db.Integer, primary_key=True)
    nickname = db.Column(db.String(255), nullable=False)
    game_time = db.Column(db.SmallInteger, nullable=False, default=0)
    game_score = db.Column(db.SmallInteger, nullable=False, default=0)
    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(ZoneInfo("Asia/Tokyo")),
        nullable=False,
    )
    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(ZoneInfo("Asia/Tokyo")),
        onupdate=lambda: datetime.now(ZoneInfo("Asia/Tokyo")),
        nullable=False,
    )
    deleted_at = db.Column(db.DateTime, nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "nickname": self.nickname,
        }

    def __repr__(self):
        return f"<Games {self.id}>"
