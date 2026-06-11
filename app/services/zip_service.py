from sqlalchemy.orm import Session
from app.models import ZipCode


def get_zip_by_code(
    db: Session,
    zip_code: str
):
    return (
        db.query(ZipCode)
        .filter(ZipCode.zip_code == zip_code)
        .first()
    )


def is_standard_zip(zip_data):
    return zip_data.zip_type == "STANDARD"