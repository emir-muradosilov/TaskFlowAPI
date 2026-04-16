from app.db.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
import datetime
from datetime import datetime
from sqlalchemy import Text, ForeignKey, DateTime
#from app.models.role import Role


class User(Base):
    __tablename__='users'
    id:Mapped[int] = mapped_column(primary_key=True)
    email:Mapped[str] = mapped_column(unique=True, index=True)
    hashed_password:Mapped[str] = mapped_column()
    is_active:Mapped[bool] = mapped_column(default=True)
    created_at:Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    # связь
    role = relationship('Role', back_populates='users')
    # внешний ключ
    role_id:Mapped[int] = mapped_column(ForeignKey('roles.id'))






