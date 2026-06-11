from app.services.event_service import (
    fetch_events,
    parse_events
)

data = fetch_events(
    40.7506,
    -73.9972
)

events = parse_events(data)

for event in events[:5]:
    print(event)