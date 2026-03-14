'''Клиент для сбора данных'''


import aiohttp
import time
from typing import Dict, Any

class DeribitClientService:
    """Клиент для взаимодействия с API Deribit."""
    
    BASE_URL = "https://www.deribit.com/api/v2/public/get_index_price"

    async def fetch_index_price(self, currency: str) -> Dict[str, Any]:
        #параметры, при помощи которых мы сообщаем внешнему API курс какой монеты мы хотим узнать
        params = {"index_name": f"{currency.lower()}_usd"}
        #создаем объект сесси
        async with aiohttp.ClientSession() as session:
            #делаем запрос
            async with session.get(self.BASE_URL, params=params) as response:
                #ожидаем статус ответа на запрос
                response.raise_for_status()
                data = await response.json()
                return {
                    "ticker": currency.upper(),
                    "price": data["result"]["index_price"],
                    "timestamp": int(time.time())
                }