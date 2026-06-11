from fastapi import FastAPI
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.zip_service import (
    get_zip_by_code,
    is_standard_zip
)

app = FastAPI()

from app.services.event_service import (
    fetch_events,
    parse_events
)
from app.crud import save_events
@app.get("/zip/{zip_code}")
def get_zip(
    zip_code: str,
    db: Session = Depends(get_db)
):

    zip_data = get_zip_by_code(
        db,
        zip_code
    )

    # ZIP does not exist
    if not zip_data:

        return {
            "message": "ZIP not found"
        }

    # ZIP exists but is not STANDARD
    if zip_data.zip_type != "STANDARD":

        return {
            "message":
            f"Events data not available. ZIP type is {zip_data.zip_type}. Only STANDARD ZIP codes are supported."
        }
    
    if not is_standard_zip(zip_data):

           return {
                "message":
                f"Events data not available. ZIP type is {zip_data.zip_type}."
}

    # STANDARD ZIP
    return zip_data

@app.get("/events/{zip_code}")
def get_events(
    zip_code: str,
    db: Session = Depends(get_db)
):

    zip_data = get_zip_by_code(
        db,
        zip_code
    )

    if not zip_data:

        return {
            "message": "ZIP not found"
        }

    if zip_data.zip_type != "STANDARD":

        return {
            "message":
            "Events data not available for this ZIP type."
        }

    raw_data = fetch_events(
        zip_data.latitude,
        zip_data.longitude
    )

    events = parse_events(
        raw_data
    )
    save_events(
    db,
    zip_code,
    events
)

    return events