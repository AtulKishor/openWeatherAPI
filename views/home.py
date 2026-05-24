import fastapi
from starlette.requests import Request
from starlette.templating import Jinja2Templates
from services.reportService import get_reports

templates = Jinja2Templates(directory='templates')

router = fastapi.APIRouter()

@router.get('/', include_in_schema=False)
async def index(request: Request):
    ctx = {
        'name': "Atul Kishor",
        'content': "I am learning fastAPI with jinja2 templating.",
        'events': await get_reports()
    }
    return templates.TemplateResponse(request, name='home/home.html', context=ctx)

@router.get("/favicon.ico", include_in_schema=False)
def favicon():
    return fastapi.responses.RedirectResponse(url='/static/img/favicon.ico')
