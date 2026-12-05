# SocialPulse — Social Media Analytics Dashboard

A full-stack, containerized web application built with **Python (Flask)**, **SQLite**, and **HTML/CSS/JS** for tracking social media engagement, managing user authentication, and administering platform analytics.

## Features
- **User Authentication & Profiles:** Secure registration and login flow (`app/auth.py`) with session management.
- **Interactive Analytics Dashboard:** Real-time metrics and visual reporting served via Flask templates (`app/main.py`, `app/templates/dashboard.html`).
- **Admin Management Panel:** Administrative controls and oversight (`app/admin.py`) backed by relational database models (`app/models.py`).
- **Containerized Deployment:** Ready to build and run consistently across environments using Docker.

## Project Structure
```text
socialpulse-dashboard/
├── app/
│   ├── __init__.py       # Flask application factory & database initialization
│   ├── auth.py           # User registration, login, and session routes
│   ├── main.py           # Core dashboard and analytics routes
│   ├── admin.py          # Administrative routes and controls
│   ├── models.py         # SQLAlchemy database models
│   └── templates/
│       └── dashboard.html
├── run.py                # Application entry point
├── app.py                # WSGI / app runner configuration
├── requirements.txt      # Python dependencies
├── Dockerfile            # Container build instructions
└── test_app.py           # Automated application tests
