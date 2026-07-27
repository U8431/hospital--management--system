# UDAY's — Hospital Management System

A Flask + SQLite web app for managing patients, doctors, appointments, and billing.

## Features

- **Patients** — register, search, view detail pages, edit, delete
- **Doctors** — manage staff profiles and availability
- **Appointments** — book, edit, cancel; linked to a patient and a doctor
- **Billing** — create bills per patient, mark paid/unpaid, track outstanding totals
- **Dashboard** — live counts and recent appointments at a glance

## Project Structure

```
hospital_management_system/
├── app/
│   ├── __init__.py          # App factory
│   ├── models.py            # SQLAlchemy models (Patient, Doctor, Appointment, Bill)
│   ├── forms.py             # WTForms form classes
│   ├── routes.py            # All routes (blueprint)
│   ├── static/css/style.css
│   └── templates/
│       ├── base.html
│       ├── dashboard.html
│       ├── patients/
│       ├── doctors/
│       ├── appointments/
│       └── billing/
├── config.py
├── run.py                   # App entry point
├── seed.py                  # Optional: populate sample data
└── requirements.txt
```

## Setup

1. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **(Optional) Seed sample data** — creates `hospital.db` with demo patients, doctors, appointments, and bills:
   ```bash
   python seed.py
   ```
   Skip this step if you'd rather start with an empty database — `run.py` creates the tables automatically on first launch.

4. **Run the app**:
   ```bash
   python run.py
   ```

5. Open **http://127.0.0.1:5000** in your browser.

## Notes

- Database: SQLite file `hospital.db`, created automatically in the project root.
- To reset the database, delete `hospital.db` and restart the app (or rerun `seed.py`).
- `SECRET_KEY` is set to a dev default in `config.py` — change it (via the `SECRET_KEY` environment variable) before any real deployment.

## Ideas for extending this project
## updated TASKS
## Project Highlights

- 4 database models (Patient, Doctor, Appointment, Bill) with relational data — one-to-many links and cascading deletes
- Full CRUD (Create, Read, Update, Delete) for every module
- Server-side form validation and CSRF protection (Flask-WTF)
- Custom-built responsive UI — no frontend framework used
- ~1,500 lines of code across 23 files

## What I'd Add Next

- User authentication and role-based access (admin vs receptionist)
- Automated tests with pytest
- Appointment conflict checking (prevent double-booking a doctor)
- PDF invoice generation for bills

- Add user authentication (admin vs. receptionist roles) with Flask-Login
- Add ward/bed management for admitted patients
- Generate a printable PDF invoice per bill
- Add appointment time-conflict validation per doctor
- Add a REST API layer (Flask-RESTful) for a future mobile app
