# 📍 ZIP Events Explorer

A ZIP-code-based Local Events & Community Happenings platform that helps users discover upcoming events near their location.

The application validates ZIP codes, fetches nearby events from the Ticketmaster API, generates AI-powered "Why Attend" summaries, stores event data in PostgreSQL, and displays everything through an interactive Streamlit dashboard.

---

# 🚀 Features

## ZIP Code Validation

- Search events using a US ZIP code
- Supports only STANDARD ZIP codes
- Returns informative messages for unsupported ZIP types

## Event Discovery

- Fetches real-time events from Ticketmaster API
- Finds events near the ZIP code location
- Displays upcoming local events and community happenings

## Event Information

For every event:

- Event Title
- Date
- Time
- Venue
- City
- State
- Description
- Event Category
- Event URL
- AI-generated "Why Attend" summary

## Dashboard Features

- Search events by ZIP code
- Search events by keyword
- Filter by category
- Sort events by:
  - Date
  - Title
  - Venue
- Recent search history
- Event metrics dashboard
- Download event data as CSV

## Database Storage

- ZIP code dataset stored in PostgreSQL
- Event data stored in PostgreSQL
- Persistent event records

---

# 🏗️ System Architecture

```text
User
 │
 ▼
Streamlit Frontend
 │
 ▼
FastAPI Backend
 │
 ├── ZIP Validation
 │
 ├── Event Processing
 │
 ├── AI Summary Generation
 │
 ▼
PostgreSQL Database
 │
 ▼
Ticketmaster API
```

---

# 📂 Project Structure

```text
ZIP_EVENTS_PROJECT/
│
├── app/
│   ├── services/
│   │   ├── ai_service.py
│   │   ├── event_service.py
│   │   └── zip_service.py
│   │
│   ├── crud.py
│   ├── database.py
│   ├── load_data.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
│
├── data/
│   ├── US.txt
│   └── zip_code_database.csv
│
├── streamlit_app/
│   └── app.py
│
├── migrations/
│
├── .env
├── create_table.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Tech Stack

### Backend

- FastAPI
- SQLAlchemy
- PostgreSQL

### Frontend

- Streamlit

### Database

- PostgreSQL

### External API

- Ticketmaster Discovery API

### Language

- Python

---

# 🗄️ Database Design

## zip_codes

Stores ZIP code information.

| Column | Description |
|----------|------------|
| zip_code | ZIP code |
| zip_type | STANDARD / PO BOX / UNIQUE |
| city | City |
| state | State |
| county | County |
| latitude | Latitude |
| longitude | Longitude |
| timezone | Timezone |
| population | Population |

---

## events

Stores fetched events.

| Column | Description |
|----------|------------|
| zip_code | ZIP searched |
| title | Event title |
| event_date | Event date |
| event_time | Event time |
| venue | Event venue |
| city | City |
| state | State |
| description | Event description |
| classification | Event category |
| why_attend | AI summary |
| url | Event URL |

---

# 🔄 Application Workflow

## Step 1

User enters ZIP code.

Example:

```text
10001
```

---

## Step 2

System validates ZIP code from PostgreSQL.

```text
STANDARD → Continue
PO BOX → Reject
UNIQUE → Reject
```

---

## Step 3

Retrieve latitude and longitude.

Example:

```text
Latitude: 40.7506
Longitude: -73.9972
```

---

## Step 4

Call Ticketmaster Discovery API.

```text
ZIP Location
    ↓
Latitude/Longitude
    ↓
Ticketmaster API
```

---

## Step 5

Receive event data.

---

## Step 6

Parse useful information.

Extract:

- Title
- Date
- Time
- Venue
- Description
- Category
- URL

---

## Step 7

Generate AI-powered "Why Attend" summary.

Example:

```text
Family-friendly event offering exciting live entertainment and community engagement.
```

---

## Step 8

Store events in PostgreSQL.

---

## Step 9

Return events to Streamlit.

---

## Step 10

Display results through dashboard.

---

# 🔑 Environment Variables

Create a `.env` file:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/zip_events

TICKETMASTER_API_KEY=YOUR_API_KEY
```

---

# 📦 Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/zip-events-explorer.git

cd zip-events-explorer
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Activate:

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🗃️ Create Database

Create PostgreSQL database:

```sql
CREATE DATABASE zip_events;
```

---

# 📥 Load ZIP Dataset

```bash
python app/load_data.py
```

---

# ▶️ Run FastAPI Backend

```bash
uvicorn app.main:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

# 🎨 Run Streamlit Frontend

```bash
streamlit run streamlit_app/app.py
```

Frontend:

```text
http://localhost:8501
```

---

# 📈 Future Improvements

- Event caching
- Interactive maps
- Personalized recommendations
- Eventbrite integration
- User accounts
- Favorite events
- Email notifications
- Event analytics dashboard

---

# 🎯 Key Learnings

This project demonstrates:

- REST API Development
- FastAPI
- SQLAlchemy ORM
- PostgreSQL
- Streamlit Dashboards
- External API Integration
- Data Validation
- Backend Architecture
- Database Design
- Full Stack Python Development

---

# 👨‍💻 Author

**Smit Patel**

ZIP Events Explorer Project

Built using FastAPI, PostgreSQL, Streamlit, and Ticketmaster API.