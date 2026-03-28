# BODH AI — Flask Edition

AI Teaching Assistant Platform built with Flask, Tailwind CSS, SQLite & Google Gemini.

## Stack
- **Backend:** Python / Flask
- **Database:** SQLite (via Python `sqlite3`)
- **AI:** Google Gemini API (`google-generativeai`)
- **Frontend:** Jinja2 templates + Tailwind CSS CDN + vanilla JS
- **Charts:** Chart.js CDN

## Setup

### 1. Clone / unzip the project
```
cd bodh-ai-flask
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment
```bash
cp .env.example .env
```
Open `.env` and add your **Gemini API key**:
```
GEMINI_API_KEY=your_key_here
SECRET_KEY=any_random_string
```
Get a free key at: https://aistudio.google.com/app/apikey

### 5. Run
```bash
python run.py
```
Visit: **http://localhost:5000**

## Features
- Teacher signup / login / logout (hashed passwords)
- Student management (add / delete / search)
- Test creation with content notes
- AI-powered grading remarks (Gemini)
- AI Chatbot assistant
- AI Lesson Plan generator
- AI Question generator (MCQs + short + descriptive)
- Analytics dashboard with Chart.js (bar + doughnut)
- Fully responsive sidebar layout with Tailwind

## Project Structure
```
bodh-ai-flask/
├── run.py
├── requirements.txt
├── .env.example
└── app/
    ├── __init__.py
    ├── database.py
    ├── routes/
    │   ├── auth_routes.py
    │   ├── main_routes.py
    │   └── api_routes.py
    ├── services/
    │   └── ai_service.py
    ├── templates/
    │   ├── layout.html
    │   ├── index.html
    │   ├── login.html
    │   ├── dashboard.html
    │   ├── students.html
    │   ├── tests.html
    │   ├── ai_tools.html
    │   ├── analytics.html
    │   └── profile.html
    └── static/
        ├── css/style.css
        └── js/app.js
```
