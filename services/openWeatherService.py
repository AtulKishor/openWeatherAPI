import httpx
from typing import Optional
from models.validationError import ValidationError

API_KEY: Optional[str] = None
BASE_URL = "http://api.openweathermap.org/geo/1.0/direct?q="

async def get_weather_report(
        city: str,
        state: Optional[str],
        country: str,
        units: Optional[str]
        ):
    q = f"{city}{','+state if state else ''},{country}&limit=2&appid={API_KEY}"
    url = BASE_URL+q
    async with httpx.AsyncClient() as client:
        resp = await client.get(url)
        if resp.status_code != 200:
            raise ValidationError(
                text=resp.text,
                status_code=resp.status_code)
    
    return resp.json()
