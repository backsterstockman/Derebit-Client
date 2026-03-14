'''Модуль для репозитория цен'''

from sqlalchemy.orm import Session
from app.prices.models import PriceHistory

class PriceRepository:
    '''Класс с запросами к бд, которые используются в эндпоинтах приложения'''
    @staticmethod
    def get_all_by_ticker(db: Session, ticker: str):
        '''
        Получить все записи по валюте
        ticker - валюта
        '''
        return db.query(PriceHistory).filter(
            PriceHistory.ticker == ticker.upper()
        ).all()

    @staticmethod
    def get_latest_by_ticker(db: Session, ticker: str):
        '''
        Получить последнюю цену валюты
        ticker - валюта
        '''
        return db.query(PriceHistory).filter(
            PriceHistory.ticker == ticker.upper()
        ).order_by(PriceHistory.timestamp.desc()).first()

    @staticmethod
    def get_by_date_range(db: Session, ticker: str, start_ts: int, end_ts: int):
        '''
        Получить все записи по валюте за определенный промежуток времени в unix
        ticker - валюта
        start_ts - начальная дата
        end_ts - конечная дата
        '''
        return db.query(PriceHistory).filter(
            PriceHistory.ticker == ticker.upper(),
            PriceHistory.timestamp >= start_ts,
            PriceHistory.timestamp <= end_ts
        ).all()