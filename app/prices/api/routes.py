'''Модуль с эндпоинтами API'''

from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from app.db.conf import get_db
from app.prices.repository import PriceRepository

router = APIRouter(prefix="/prices", tags=["Prices"])

@router.get("/all")
def get_all_prices(ticker: str = Query(..., example="BTC"), db: Session = Depends(get_db)):
    '''
    Получить все записи с ценами
    ticker - валюта
    '''
    return PriceRepository.get_all_by_ticker(db, ticker)

@router.get("/latest")
def get_latest_price(ticker: str = Query(..., example="BTC"), db: Session = Depends(get_db)):
    '''
    Получить последнюю цену
    ticker - валюта
    '''
    result = PriceRepository.get_latest_by_ticker(db, ticker)
    if not result:
        raise HTTPException(status_code=404, detail="No data found")
    return result

@router.get("/filter")
def get_prices_by_date(
    ticker: str = Query(...),
    start_ts: int = Query(...),
    end_ts: int = Query(...),
    db: Session = Depends(get_db)
):
    '''
    Получить все записи по валюте за определенный промежуток времени в unix
    ticker - валюта
    start_ts - начальная дата
    end_ts - конечная дата
    '''
    return PriceRepository.get_by_date_range(db, ticker, start_ts, end_ts)