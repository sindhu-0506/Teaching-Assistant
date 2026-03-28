# 🎓 BODH AI — AI Teaching Assistant Platform

> An intelligent web-based platform that empowers teachers with AI-powered tools for content generation, exam creation, student management, and performance analytics.

---

## 🚀 Live Demo

> Deployed on Render → [https://teaching-assistant-x1us.onrender.com](https://teaching-assistant-x1us.onrender.com)

---

## 📌 About The Project

BODH AI is a full-stack EdTech SaaS prototype built for teachers. It combines the power of Groq's LLaMA AI with a clean, modern dashboard to help teachers:

- Generate lesson plans and teaching content instantly
- Create exam questions using AI
- Manage students and track their performance
- Get AI-generated feedback and remarks on student scores
- View class analytics with interactive charts

This is not a basic academic project — it's designed to feel like a real startup EdTech product.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔐 Teacher Authentication | Secure signup, login, logout with hashed passwords |
| 👩‍🎓 Student Management | Add, view, and delete students per teacher |
| 📝 Test Management | Create tests, set max marks, store content |
| 🤖 AI Question Generator | Generate MCQs, short answers & descriptive questions by topic |
| 📋 AI Lesson Planner | Generate full lesson plans with objectives and activities |
| 💬 AI Chatbot Assistant | Chat with AI for teaching help and classroom ideas |
| ✍️ AI Remarks | Auto-generate performance remarks when entering student marks |
| 📊 Analytics Dashboard | View class performance charts using Chart.js |
| 📱 Responsive UI | Clean, modern sidebar dashboard — works on all screen sizes |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | Python, Flask |
| **Frontend** | HTML, CSS, JavaScript, Bootstrap |
| **Database** | SQLite |
| **AI API** | Groq API (LLaMA 3.3 70B) |
| **Charts** | Chart.js |
| **Templating** | Jinja2 |
| **Deployment** | Render |

---

## 📁 Project Structure

```
bodh-ai-flask/
│
├── run.py                  # App entry point
├── requirements.txt        # Python dependencies
├── Procfile                # Render deployment config
├── .env                    # Environment variables (not committed)
├── .env.example            # Example env file
│
└── app/
    ├── __init__.py         # App factory
    ├── database.py         # DB connection & schema
    │
    ├── routes/
    │   ├── main_routes.py  # Page routes
    │   ├── auth_routes.py  # Login/signup/logout
    │   └── api_routes.py   # AI & data API endpoints
    │
    ├── services/
    │   └── ai_service.py   # Groq AI integration
    │
    ├── templates/          # Jinja2 HTML templates
    │   ├── layout.html
    │   ├── index.html
    │   ├── login.html
    │   ├── dashboard.html
    │   ├── students.html
    │   ├── tests.html
    │   ├── ai_tools.html
    │   └── analytics.html
    │
    └── static/
        ├── css/style.css
        └── js/app.js
```
## 🤖 AI Capabilities

Powered by **Groq's LLaMA 3.3 70B** model — fast, free, and highly capable.

- **Lesson Plan Generator** — Full structured lesson plans with objectives, activities & assessment
- **Question Generator** — MCQs with answers, short answer & descriptive questions with marking scheme
- **AI Chatbot** — Teaching assistant for classroom queries and ideas
- **Auto Remarks** — Performance-based remarks generated when entering student scores

---

## 📊 Analytics

- Average marks per test
- Class performance trends
- Visual charts using Chart.js

---

## 🔐 Security

- Passwords hashed using Werkzeug
- Session-based authentication
- Protected routes (login required)
- API keys stored in environment variables

---

## 👩‍💻 Developer

Built by **Sindhu** as an AI-powered EdTech SaaS prototype.

---

## 📄 License

This project is for educational and demonstration purposes.
