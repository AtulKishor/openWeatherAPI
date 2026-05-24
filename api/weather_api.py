from typing import Optional, List
import fastapi
from fastapi import Depends
from models.location import Location
from models.report import Report, ReportSubmittal
from services.openWeatherService import get_weather_report
from services.reportService import add_report, get_reports

from models.validationError import ValidationError

router = fastapi.APIRouter()

# @router.get('/api/weather/{city}')
# def weather(city: str, 
#             state: Optional[str] = None, # pass it as query params
#             country: str = 'India', # pass it as query params
#             units: Optional[str] = 'metric'): # pass it as query params
#     return f'weather data response: {city}, {state}, {country} in {units}'

@router.get('/api/weather/{city}')
async def weather(loc: Location = Depends(), # passing city; can pass other models too inside Location model
                    units: Optional[str] = 'metric'):
    try:
        return await get_weather_report(loc.city, loc.state, loc.country, units)
    except ValidationError as ve:
        return fastapi.Response(
            content=str(ve), status_code=ve.status_code)
    except Exception as e:
        return fastapi.Response(
            content=str(e), status_code=500)


@router.get('/api/reports', name='all_reports', response_model=List[Report])
async def reports_get() -> List[Report]:
    return await get_reports()

@router.post('/api/reports', name='add_report', status_code=201, response_model=Report)
async def reports_post(report_submittal: ReportSubmittal) -> Report:
    d, loc = report_submittal.description, report_submittal.location
    report = await add_report(description=d, location=loc)
    return report
 