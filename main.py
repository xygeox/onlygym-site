from fastapi import FastAPI, Request, Form
from sqlalchemy import select
from starlette.responses import HTMLResponse
from starlette.exceptions import HTTPException as StarletteHTTPException, HTTPException
from fastapi.exception_handlers import http_exception_handler
from data import Trainer, Slot, Booking, News
from data.db_sessions import Base, engine, Session
from seed import seed_data
from fastapi.templating import Jinja2Templates
from occupancy_service import occupancy_info
from admin import router as admin_router
from fastapi.staticfiles import StaticFiles
from config import GYM_INFO

Base.metadata.create_all(engine)
seed_data()

app = FastAPI()
app.include_router(admin_router)
app.mount('/static', StaticFiles(directory='static'), name='static')
templates = Jinja2Templates(directory='templates')


@app.get('/', response_class=HTMLResponse)
def index(request: Request):
    with Session.begin() as session:
        trainers = session.scalars(select(Trainer)).all()
        current_occupancy = occupancy_info()
        news = select(News).order_by(News.id.desc()).limit(8)
        posts = session.scalars(news).all()
        return templates.TemplateResponse(request=request, name='index.html',
                                          context={'trainers': trainers, 'current_occupancy': current_occupancy,
                                                   'posts': posts, 'gym_info': GYM_INFO})


@app.get('/book/{trainer_id}', response_class=HTMLResponse)
def book_page(request: Request, trainer_id: int, slot_id: int | None = None, t_type: str | None = None):
    with Session.begin() as session:
        trainer = session.get(Trainer, trainer_id)
        if not trainer:
            raise HTTPException(404, 'Тренер не найден')

        slots_by_date = {}
        slots = sorted(trainer.slots, key=lambda s: s.dt)
        for s in slots:
            if s.status == 'booked':
                continue
            day = s.dt.strftime('%d.%m.%Y')
            if day not in slots_by_date:
                slots_by_date[day] = []
            slots_by_date[day].append(s)

        # извлекаем параметры из ссылки и предаем выбранное
        # окно записи в booking.html
        selected_slot = None
        if slot_id is not None:
            selected_slot = session.get(Slot, slot_id)
        return templates.TemplateResponse(request=request, name='book.html',
                                          context={'trainer': trainer, 'slots': slots_by_date,
                                                   'selected_slot': selected_slot, 't_type': t_type})


@app.post('/book/{trainer_id}', response_class=HTMLResponse)
def create_booking(request: Request, slot_id: int = Form(), t_type: str = Form(),
                   client_phone: str = Form(), client_name: str = Form()):
    with Session.begin() as session:
        slot = session.get(Slot, slot_id)  # извлекаем объект окошка
        if not slot or slot.status == 'booked':
            raise HTTPException(400, 'Это окошко уже занято')

        # изменяем статус окошка
        if t_type == 'solo':
            slot.status = 'booked'
        else:
            if slot.status == 'free':
                slot.status = 'split_open'
            else:
                slot.status = 'booked'

        # отмечаем запись клиента
        booking = Booking(
            slot_id=slot.id,
            training_type=t_type,
            client_name=client_name,
            client_phone='+7' + client_phone
        )
        session.add(booking)
        return templates.TemplateResponse(
            request=request,
            name='success.html',
            context={'trainer': slot.trainer, 'slot': slot, 'booking': booking}
        )


@app.exception_handler(StarletteHTTPException)
async def handle_error(request, exc):
    if exc.status_code == 404:
        return templates.TemplateResponse(request=request, name='404.html', context={}, status_code=404)
    return await http_exception_handler(request, exc)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
