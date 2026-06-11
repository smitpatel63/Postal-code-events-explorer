from pydantic import BaseModel


class ZipResponse(BaseModel):

    zip_code: str

    zip_type: str

    primary_city: str

    state: str

    latitude: float

    longitude: float

    class Config:
        from_attributes = True