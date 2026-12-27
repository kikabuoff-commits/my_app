import os
import sys

from sqlalchemy import create_engine, Column, Integer, String, Float, inspect
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()


class Record(Base):
    __tablename__ = 'records'
    id = Column(Integer, primary_key=True)
    culture = Column(String)
    year = Column(Integer)
    area = Column(Float)
    yield_ = Column(Float)
    produced = Column(Float)
    purchased = Column(Float)
    sold_workers = Column(Float)
    sold_outside = Column(Float)
    seeds = Column(Float)
    end_balance = Column(Float)


def db_path():
    base = os.path.dirname(sys.executable if getattr(sys, 'frozen', False)
                           else os.path.abspath(__file__))
    return os.path.join(base, 'harvest.db')


engine = create_engine(f'sqlite:///{db_path()}')

_insp = inspect(engine)
if _insp.has_table('records'):
    _cols = {c['name'] for c in _insp.get_columns('records')}
    if _cols != set(Record.__table__.columns.keys()):
        Record.__table__.drop(engine)
Base.metadata.create_all(engine)
session = sessionmaker(bind=engine)()

YIELD = {'Подсолнечник': 35, 'Ячмень': 30, 'Пшеница': 31}
CULTURES = list(YIELD)
START_BALANCE = 2000
