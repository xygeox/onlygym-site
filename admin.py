from datetime import datetime
from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy import select
from vk_service import sync_vk_news
from data.db_sessions import Session
from data import Occupancy, Trainer, Slot
from occupancy_service import occupancy_info
from config import ADMIN_LOGIN, ADMIN_PASSWORD

router = APIRouter()
templates = Jinja2Templates(directory='templates')


@router.get('/login', response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse(request=request, name='login.html', context={})


@router.post('/login', response_class=HTMLResponse)
def login_check(request: Request, login: str = Form(), password: str = Form()):
    if login == ADMIN_LOGIN and password == ADMIN_PASSWORD:
        resp = RedirectResponse('/admin', status_code=303)
        resp.set_cookie(key='is_admin', value='yes')  # не дает открыть /admin без авторизации
        return resp
    return templates.TemplateResponse(request=request, name='login.html', context={})


@router.get('/admin', response_class=HTMLResponse)
def admin_page(request: Request):
    if request.cookies.get('is_admin') != 'yes':
        return RedirectResponse('/login', status_code=303)
    current_occupancy = occupancy_info()
    with Session.begin() as session:
        trainers = session.scalars(select(Trainer)).all()

        return templates.TemplateResponse(request=request, name='admin.html',
                                          context={'trainers': trainers, 'current_occupancy': current_occupancy})


@router.get('/admin/set_occupancy/{count}')
def set_occupancy(request: Request, count: int):
    if request.cookies.get('is_admin') != 'yes':
        return RedirectResponse('/login', status_code=303)
    if count < 0:
        count = 0
    with Session.begin() as session:
        session.add(Occupancy(people_count=count))
    return RedirectResponse('/admin', status_code=303)


@router.post('/admin/add_slot')
def create_slot(request: Request, trainer_id: int = Form(), slot_date: str = Form(),
                slot_time: str = Form()):
    if request.cookies.get('is_admin') != 'yes':
        return RedirectResponse('/login', status_code=303)
    with Session.begin() as session:
        slot = Slot(
            trainer_id=trainer_id,
            dt=datetime.fromisoformat(f"{slot_date} {slot_time}"),
            status='free',
        )
        session.add(slot)
        return RedirectResponse('/admin', status_code=303)


@router.post('/admin/add_trainer')
def create_trainer(request: Request, name: str = Form(), solo: int = Form(),
                   split: int = Form(), about: str = Form()):
    if request.cookies.get('is_admin') != 'yes':
        return RedirectResponse('/login', status_code=303)
    with Session.begin() as session:
        trainer = Trainer(
            name=name,
            price_solo_hour=solo,
            price_split_hour=split,
            description=about
        )
        session.add(trainer)
        return RedirectResponse('/admin', status_code=303)


@router.get('/admin/sync_vk')
def sync_vk(request: Request):
    if request.cookies.get('is_admin') != 'yes':
        return RedirectResponse('/login', status_code=303)
    sync_vk_news()
    return RedirectResponse('/admin', status_code=303)


# выход из панели администратора
@router.get('/logout')
def logout():
    resp = RedirectResponse('/', status_code=303)
    resp.delete_cookie('is_admin')
    return resp
