from app.db.base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
import datetime
from datetime import datetime
from sqlalchemy import Text, ForeignKey, DateTime
#from app.models.user import User


class Role(Base):
    __tablename__ = 'roles'
    id:Mapped[int] = mapped_column(primary_key=True)
    name:Mapped[str] = mapped_column(unique=True, nullable=False)
    description:Mapped[str] = mapped_column(Text, nullable=True)
    is_active :Mapped[bool] = mapped_column(default=True)
    # связь
    users = relationship('User', back_populates='role')
