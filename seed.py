from datetime import datetime
from sqlalchemy import select
from data.db_sessions import Session
from data import Trainer, Slot, Occupancy


def seed_data():
    with Session.begin() as session:
        trainers = session.scalars(select(Trainer)).all()
        if not trainers:
            t1 = Trainer(
                name="Артём Соколов",
                price_solo_hour=1200,
                price_split_hour=1800,
                description="Силовой тренинг и постановка техники"
            )
            t1.slots.extend([
                Slot(dt=datetime(2026, 12, 20, 18, 0), status="free"),
                Slot(dt=datetime(2026, 12, 20, 19, 0), status="free"),
            ])

            t2 = Trainer(
                name="Иван Волков",
                price_solo_hour=1500,
                price_split_hour=2000,
                description="Опыт работы 4 года. Комфортный старт для новичков, снижение веса, работа над осанкой и рельефом."
            )
            t2.slots.extend([
                Slot(dt=datetime(2026, 12, 20, 18, 0), status="free"),
                Slot(dt=datetime(2026, 12, 20, 19, 0), status="free"),
                Slot(dt=datetime(2026, 12, 20, 15, 0), status="free"),
                Slot(dt=datetime(2026, 12, 20, 17, 0), status="free"),
                Slot(dt=datetime(2026, 12, 22, 18, 0), status="free"),
                Slot(dt=datetime(2026, 12, 21, 19, 0), status="free"),
                Slot(dt=datetime(2026, 12, 25, 15, 0), status="free"),
                Slot(dt=datetime(2026, 12, 22, 17, 0), status="free")
            ])

            t3 = Trainer(
                name="Елена Попова",
                price_solo_hour=1500,
                price_split_hour=1800,
                description="Тонус тела, жиросжигание, укрепление спины и разбор рациона под ваш график жизни."
            )
            t3.slots.extend([
                Slot(dt=datetime(2026, 12, 20, 11, 0), status="free"),
                Slot(dt=datetime(2026, 12, 20, 12, 0), status="free"),
                Slot(dt=datetime(2026, 12, 20, 16, 0), status="free"),
                Slot(dt=datetime(2026, 12, 20, 17, 0), status="free")
            ])

            occ = Occupancy(people_count=7)

            session.add_all([t1, t2, t3, occ])
