def generate_why_attend(event_title):

    title = event_title.lower()

    if "football" in title:
        return (
            "Great opportunity for sports fans "
            "to enjoy a live game atmosphere."
        )

    if "concert" in title:
        return (
            "Perfect for music lovers looking "
            "for live entertainment."
        )

    if "festival" in title:
        return (
            "Family-friendly event with local "
            "community engagement."
        )

    return (
        "A popular local event offering "
        "entertainment and community engagement."
    )