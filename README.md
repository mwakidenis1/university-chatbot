# University Chatbot

A Flask-based university information chatbot for Meru University of Science & Technology (MUST).

## Features

- Web chat UI at `http://127.0.0.1:5000`
- REST endpoint `POST /chat` that accepts `{"message": "..."}` and returns `{"response": "..."}`
- Answers questions about programmes, admissions, fees, intakes, campuses, short courses, TVET diplomas/certificates, announcements, and university contacts
- Always replies — even with typos (e.g. "omputer" → "computer science") and even when the database is unavailable, thanks to a built-in knowledge base from the MUST 2025–2026 prospectus
- Optional MySQL backend (`university_chatbot`) for FAQs, courses, admissions, announcements, and fee structures

## Project structure

```
app.py                 # Flask server: GET / and POST /chat
chatbot.py             # get_response() — routes queries; hardcoded knowledge base + DB lookup
database.py            # create_connection() — MySQL via env vars DB_HOST/DB_USER/DB_PASSWORD/DB_NAME
templates/index.html   # Chat UI (JS fetch to /chat)
static/css/style.css   # Styles
static/images/         # Assets
seed_faqs.sql          # Seed FAQ data for the faqs table
seed_announcements.sql # Seed announcement data for the announcements table
add_programme_units.sql# Seed programme_units table
requirements.txt       # Python dependencies
README.md              # This file
```

## Run locally

### 1. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 2. (Optional) Configure the MySQL database

The chatbot works without a database, but to use the DB-backed tables (FAQs, courses, admissions, announcements, fees), set these environment variables:

```powershell
$env:DB_HOST = "localhost"
$env:DB_USER = "root"
$env:DB_PASSWORD = "your-database-password"
$env:DB_NAME = "university_chatbot"
```

Then create the database and tables, and load seed data:

```powershell
mysql -u root -p university_chatbot < seed_faqs.sql
mysql -u root -p university_chatbot < seed_announcements.sql
mysql -u root -p university_chatbot < add_programme_units.sql
```

(You will still need to create the `courses`, `admissions`, and `fee_structures` tables yourself if you want those features.)

### 3. Start the app

```powershell
python app.py
```

The app is available at **http://127.0.0.1:5000**.

## Usage

Open `http://127.0.0.1:5000` in a browser and type a message, e.g.:

- `computer science` — BSc Computer Science details
- `fees` — tuition fee information
- `intake` — January, May, September intakes
- `diploma` — TVET diploma programmes
- `contact` — MUST phone, email, address
- `short course` — ICDL, Huawei, Cisco, CCTV
- `omputer` — typo-tolerant suggestion for "computer science"

Or use the API directly:

```powershell
$body = @{ message = "computer science" } | ConvertTo-Json
Invoke-RestMethod -Uri http://127.0.0.1:5000/chat -Method Post -Body $body -ContentType "application/json"
```

## Notes

- Do not commit database credentials. Set `DB_*` variables in the environment where the app runs.
- The hardcoded knowledge base means the bot always returns a reply, even with no database configured.
- Development server: `app.run(debug=False)`. For production, use gunicorn: `gunicorn -w 4 app:app`.
