from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from database import Base

class Category(Base):
    __tablename__ = 'categories'

    name: Mapped[str]
    short_name: Mapped[str]
    desc: Mapped[str]
    long_desc: Mapped[str]

    # price: Mapped[float] = mapped_column(server_default=0)
