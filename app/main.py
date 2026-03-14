'''Инициализация приложения и подключение роутера'''

from fastapi import FastAPI
from app.prices.api.routes import router as price_router

app = FastAPI(title="Deribit Index Price API")

# Подключаем роутер
app.include_router(price_router)
