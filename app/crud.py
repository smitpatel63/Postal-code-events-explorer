from app.models import Event


def save_events(
    db,
    zip_code,
    events
):

    for event in events:

        db.add(
            Event(
                zip_code=zip_code,
                title=event["title"],
                event_date=event["date"],
                event_time=event["time"],
                venue=event["venue"],
                city=event["city"],
                state=event["state"],
                why_attend=event["why_attend"],
                url=event["url"],
                description=event["description"],
                classification=event["classification"]
            )
        )

    db.commit()