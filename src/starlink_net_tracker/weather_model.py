from pydantic import BaseModel
from datetime import datetime
import httpx

class Weather(BaseModel):
    latitude: float
    longitude: float
    timezone: str
    datetime: datetime
    temperature_c: float
    humidity_pct: float
    precipitation_mm: float
    wind_speed_kmh: float

    async def obtain_current_weather(url: str):
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(url)
                response.raise_for_status()
                response_json = response.json()
                return Weather(
                    latitude=response_json["latitude"],
                    longitude=response_json["longitude"],
                    timezone=response_json["timezone_abbreviation"],
                    datetime=response_json["current"]["time"],
                    temperature_c=response_json["current"]["temperature_2m"],
                    humidity_pct=response_json["current"]["relative_humidity_2m"],
                    precipitation_mm=response_json["current"]["precipitation"],
                    wind_speed_kmh=response_json["current"]["wind_speed_10m"]
                )
            except httpx.HTTPStatusError:
                if response.status_code >= 500:
                    pass
                else:
                    raise httpx.HTTPStatusError(f'The request produced a {response.status_code} ERROR code.', request=response.request, response=response)



