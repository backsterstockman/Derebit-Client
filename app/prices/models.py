'''Модели данных SQLAlchemy'''


from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Float, BigInteger

#класс, от которого наследуются модели sqlalchemy
class Base(DeclarativeBase):
    pass

class PriceHistory(Base):
    '''Модель, хранящая цены и даты цен в unix'''
    __tablename__ = "price_history"

    id: Mapped[int] = mapped_column(primary_key=True)
    ticker: Mapped[str] = mapped_column(String(20), index=True)
    price: Mapped[float] = mapped_column(Float)
    timestamp: Mapped[int] = mapped_column(BigInteger) #UNIX время