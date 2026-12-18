# CareerConnect – Job Board Platform API

## Project Overview

CareerConnect is a backend Job Board Platform API built with Django and Django REST Framework. It connects employers who want to publish job opportunities with candidates who want to find jobs and submit applications.

## Features

- User registration and authentication for employers and candidates.
- Employer profiles and company information.
- Job creation, listing, searching, and filtering.
- Resume uploads (PDF, DOC, and DOCX).
- Job applications and application tracking.
- Application status management by employers.
- Role-based permissions for candidates and employers.
- Interactive API documentation using Swagger UI.

## Technologies Used

- Python 3.13
- Django
- Django REST Framework
- SQLite
- Django REST Framework Token Authentication
- drf-spectacular

## Project Setup

### 1. Clone the repository

```bash
git clone https://github.com/adebusola12
```

### 2. Navigate to the project folder

```bash
cd codealpha_tasks/Job-Board-Platform
```

### 3. Create and activate a virtual environment

Windows PowerShell:

```powershell
py -3.13 -m venv venv
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Start the development server

```bash
python manage.py runserver
```

The API will be available at:

`http://127.0.0.1:8000/`

## API Documentation

Once the development server is running, access the interactive Swagger documentation at:

`http://127.0.0.1:8000/api/docs/`

API schema:

`http://127.0.0.1:8000/api/schema/`

## Main API Endpoints

| Feature | Endpoint | Method |
|---|---|---|
| Register | `/api/auth/register/` | POST |
| Login | `/api/auth/login/` | POST |
| List/Create Jobs | `/api/jobs/` | GET / POST |
| Upload/List Resumes | `/api/resumes/` | GET / POST |
| Applications | `/api/applications/` | GET / POST |
| Application Details | `/api/applications/{id}/` | GET / PATCH / DELETE |

## Authentication

The API uses token-based authentication.

After logging in, copy the authentication token and use the **Authorize** button in Swagger UI.

Enter the token in this format:

```text
Token YOUR_AUTH_TOKEN
```

Different permissions apply to employers and candidates.

## User Roles

**Employers**
- Create and manage their job listings.
- View applications submitted to their jobs.
- Update application statuses.

**Candidates**
- Browse and search available jobs.
- Upload resumes.
- Apply for jobs.
- Track application statuses.

## Developer

Developed as part of the CodeAlpha Backend Development Internship.