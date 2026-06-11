from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float

from app.database import Base


class ZipCode(Base):
    __tablename__ = "zip_codes"

    id = Column(Integer, primary_key=True, index=True)

    zip_code = Column(String, unique=True, index=True)

    zip_type = Column(String)

    primary_city = Column(String)

    state = Column(String)

    county = Column(String)

    country = Column(String)

    latitude = Column(Float)

    longitude = Column(Float)

    timezone = Column(String)

    population = Column(Integer)

class Event(Base):

    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)

    zip_code = Column(String)

    title = Column(String)

    event_date = Column(String)

    event_time = Column(String)

    venue = Column(String)

    city = Column(String)

    state = Column(String)

    description = Column(String)

    classification = Column(String)

    why_attend = Column(String)

    url = Column(String)