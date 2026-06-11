import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="Local Events & Community Happenings",
    page_icon="📍",
    layout="wide"
)

st.title("📍 Local Events & Community Happenings")

st.markdown(
    """
Discover upcoming events, activities, and community happenings
near your ZIP code.
"""
)

if "history" not in st.session_state:
    st.session_state.history = []

zip_code = st.text_input(
    "Enter ZIP Code",
    placeholder="10001"
)

search_clicked = st.button(
    "🔍 Search Events",
    use_container_width=True
)

if search_clicked:

    if zip_code:

        if zip_code not in st.session_state.history:
            st.session_state.history.insert(
                0,
                zip_code
            )

        with st.spinner(
            "Finding local events..."
        ):

            response = requests.get(
                f"http://127.0.0.1:8000/events/{zip_code}"
            )

            data = response.json()

        if isinstance(data, dict):

            st.error(
                data.get(
                    "message",
                    "Something went wrong."
                )
            )

        else:

            categories = ["All"] + sorted(
                list(
                    set(
                        event.get(
                            "classification",
                            "Other"
                        )
                        for event in data
                    )
                )
            )

            with st.sidebar:

                st.header("🔎 Filters")

                search_term = st.text_input(
                    "Search Event"
                )

                category = st.selectbox(
                    "Category",
                    categories
                )

                sort_option = st.selectbox(
                    "Sort By",
                    [
                        "Date",
                        "Title",
                        "Venue"
                    ]
                )

                st.divider()

                st.subheader(
                    "🕒 Recent Searches"
                )

                for item in st.session_state.history[:5]:
                    st.write(item)

            if search_term:

                data = [
                    event
                    for event in data
                    if search_term.lower()
                    in event["title"].lower()
                ]

            if category != "All":

                data = [
                    event
                    for event in data
                    if event.get(
                        "classification",
                        "Other"
                    ) == category
                ]

            if sort_option == "Date":

                data = sorted(
                    data,
                    key=lambda x:
                    x.get("date", "")
                )

            elif sort_option == "Title":

                data = sorted(
                    data,
                    key=lambda x:
                    x.get("title", "")
                )

            else:

                data = sorted(
                    data,
                    key=lambda x:
                    x.get("venue", "")
                )

            unique_venues = len(
                set(
                    event["venue"]
                    for event in data
                )
            )

            unique_categories = len(
                set(
                    event.get(
                        "classification",
                        "Other"
                    )
                    for event in data
                )
            )

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "🎟 Events",
                    len(data)
                )

            with col2:
                st.metric(
                    "📍 Venues",
                    unique_venues
                )

            with col3:
                st.metric(
                    "🏷 Categories",
                    unique_categories
                )

            st.divider()

            csv_df = pd.DataFrame(data)

            st.download_button(
                "⬇ Download Events CSV",
                csv_df.to_csv(
                    index=False
                ),
                "events.csv",
                "text/csv"
            )

            st.divider()

            def get_icon(category):

                icons = {
                    "Sports": "🏈",
                    "Music": "🎵",
                    "Arts & Theatre": "🎭",
                    "Family": "👨‍👩‍👧‍👦"
                }

                return icons.get(
                    category,
                    "📍"
                )

            for event in data:

                category_name = event.get(
                    "classification",
                    "Other"
                )

                icon = get_icon(
                    category_name
                )

                with st.container(
                    border=True
                ):

                    st.subheader(
                        f"{icon} {event['title']}"
                    )

                    col1, col2 = st.columns(
                        [4, 1]
                    )

                    with col1:

                        st.caption(
                            f"{event['date']} • {event['time']}"
                        )

                        st.write(
                            f"📍 {event['venue']}"
                        )

                        st.write(
                            f"🏙 {event['city']}, {event['state']}"
                        )

                        st.write(
                            f"🏷 Category: {category_name}"
                        )

                        st.success(
                            f"💡 Why Attend: {event['why_attend']}"
                        )

                        with st.expander(
                            "View Details"
                        ):

                            st.write(
                                event[
                                    "description"
                                ]
                            )

                    with col2:

                        st.link_button(
                            "🎟 Open Event",
                            event["url"],
                            use_container_width=True
                        )

    else:

        st.warning(
            "Please enter a ZIP code."
        )