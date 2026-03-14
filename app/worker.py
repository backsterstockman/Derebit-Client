'''Модуль Celery'''

import asyncio
from celery import Celery
from app.services import DeribitClientService
from app.db.conf import SessionLocal, engine
from app.prices.models import PriceHistory, Base

#создаем таблицы при старте
Base.metadata.create_all(bind=engine)

celery_app = Celery(
    "tasks",
    broker="redis://redis:6379/0",#redis хранит задачи
    backend="redis://redis:6379/0"#redis хранит результаты задач
)


async def _fetch_and_save():
    '''ф-ия для фетча курса c deribit'''
    client = DeribitClientService()
    db = SessionLocal()
    try:
        for symbol in ["BTC", "ETH"]:
            data = await client.fetch_index_price(symbol)
            record = PriceHistory(
                ticker=data["ticker"],
                price=data["price"],
                timestamp=data["timestamp"]
            )
            #добавляем объект в сессию
            db.add(record)
        #записываем данные в бд
        db.commit()
    finally:
        #закрываем соединение с бд
        db.close()

#celery синхронный, поэтому метод тоже
@celery_app.task(name="fetch_prices_task")
def fetch_prices_task():
    """Синхронная обертка для запуска асинхронного клиента."""
    asyncio.run(_fetch_and_save())


#настраиваем фетч курса на один раз в минуту
celery_app.conf.beat_schedule = {
    "fetch-prices-every-minute": {
        "task": "fetch_prices_task",
        "schedule": 60.0,
    },
}