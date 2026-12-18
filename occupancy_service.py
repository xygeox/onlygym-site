from sqlalchemy import select
from data.db_sessions import Session
from data import Occupancy

MAX_CAPACITY = 22


def occupancy_info():
    with Session.begin() as session:
        records = session.scalars(select(Occupancy).order_by(Occupancy.id.desc())).all()

        if not records:
            count = 0
            updating_time = "нет данных"
        else:
            count = records[0].people_count
            updating_time = records[0].updated_at.strftime("%d.%m в %H:%M")

    percent = min(round(count / MAX_CAPACITY * 100), 100)

    if count <= 8:
        label = "Свободно"
        color = "success"
    elif count <= 15:
        label = "Комфортно"
        color = "warning"
    else:
        label = "Час пик"
        color = "danger"

    return {
        "count": count,
        "percent": percent,
        "label": label,
        "color": color,
        "updated_at": updating_time,
    }
