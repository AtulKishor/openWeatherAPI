import fastapi
import uvicorn
import json
from pathlib import Path
from starlette.staticfiles import StaticFiles

from views import home
from api import weather_api
from services import openWeatherService

PORT = 8000
api = fastapi.FastAPI() # docs_url=None to remove api docs, title="Weather API"


def configure():
    configure_route()
    configure_api_keys()


def configure_api_keys():
    file = Path('settings.json').absolute()
    if not file.exists():
        raise FileNotFoundError('File not found')
    with open('settings.json') as fhand:
        openWeatherService.API_KEY = json.load(fhand).get('API_KEY')


def configure_route():
    api.mount('/static', StaticFiles(directory='static'), name='static')
    api.include_router(home.router)
    api.include_router(weather_api.router)


if __name__=='__main__':
    configure()
    uvicorn.run('main:api', port=PORT, reload=True)
else:
    configure()