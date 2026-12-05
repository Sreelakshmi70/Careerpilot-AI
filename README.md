# CareerPilot AI 🚀
### Intelligent AI-Powered Career Development & Recruitment Platform

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-6.0.7-092E20.svg)](https://www.djangoproject.com/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3.svg)](https://getbootstrap.com/)
[![Tests](https://img.shields.io/badge/Tests-44%20Passed-brightgreen.svg)]()
[![License](https://img.shields.io/badge/License-MIT-green.svg)]()

**CareerPilot AI** is a comprehensive, production-ready web platform that bridges the gap between job-seeking candidates and talent recruiters. Featuring an intelligent rule-based ATS resume parser, automated job-match scoring, role-specific mock interview simulations, and role-based recruitment tracking, CareerPilot AI empowers candidates to elevate their career trajectory while streamlining hiring for employers.

---

## 🌟 Key Features

### 🎓 For Candidates / Job Seekers
* **⚡ AI ATS Resume Analyzer**:
  * Upload PDF resumes to receive an instant **ATS Score (out of 100)**.
  * Deep extraction of technical skills across 40+ career tracks and 10+ industries.
  * Automatic role prediction based on extracted skill sets and section detection (Education, Skills, Experience, Projects).
  * Impact analysis scoring action verbs, quantitative metrics, and contact completeness.
  * Actionable strengths, weaknesses, and improvement recommendations.
* **🔍 Intelligent Job Discovery**:
  * Browse active job openings with multi-criteria search and filtering (keyword search, job type, experience level, and location).
  * **1-Click AI Application**: Evaluates the candidate's latest resume against job requirements in real-time, generating an ATS match score, matched skills, and missing skills.
* **📋 Application Tracker**: Real-time status tracking (*Under Review*, *Shortlisted*, *Interview Scheduled*, *Hired*, *Rejected*).
* **🎙️ AI Mock Interview Simulation**:
  * Interactive technical interview simulator tailored to the candidate's target role.
  * Automated answer evaluation with keyword matching and instant scoring feedback.
* **🗺️ Career Learning Roadmap**: Generates personalized learning paths based on missing skills detected in resumes.
* **👤 Candidate Profile**: Manage contact information, key skill tags, location, and GitHub/LinkedIn profiles.

### 💼 For Recruiters / Employers
* **🏢 ATS Recruiter Dashboard**:
  * High-level hiring metrics: Total Jobs, Total Applicants, and Shortlisted Candidates.
* **➕ Job Posting Engine**:
  * Create job vacancies with customizable requirements, qualifications, skills, experience choices, salary, and deadlines.
* **📊 AI-Ranked Applicant Tracking**:
  * View applicant pools automatically sorted by **AI Match Score in descending order**.
  * Instant access to applicant resumes, match summaries, matched vs. missing skills.
* **🔄 Status Pipeline & Candidate Alerts**:
  * Update candidate application stages with automated email notifications delivered to the candidate.
* **🏢 Company Profile Management**:
  * Customize organization branding, company website, location headquarters, and recruiter designation.

### 🛡️ Security & Architecture
* **Role-Based Access Control (RBAC)**: Custom decorators (`@student_required`, `@recruiter_required`) strictly isolate student and recruiter views.
* **Server-Side File Validation**: Enforces PDF header magic bytes (`%PDF`), extension validation, and a strict 5MB upload ceiling.
* **Authentication & Recovery**:
  * Custom user model using email authentication with role selection.
  * Session-persistent "Keep me signed in" options and show/hide password toggles.
  * Full password reset workflow with tokenized email verification.
* **Environment Configuration**: Resilient `.env` loading for `SECRET_KEY`, `DEBUG`, and database parameters.

---

## 🛠️ Technology Stack

| Component | Technology |
| :--- | :--- |
| **Backend Framework** | Python 3.13, Django 6.0.7, Django REST Framework |
| **Frontend UI** | HTML5, CSS3, Bootstrap 5.3, Custom SaaS Theme (`auth.css`, `base.css`) |
| **Parsing & AI Engine** | `pdfplumber`, `pdfminer.six`, `pypdfium2`, Regex Heuristics, Skill Taxonomies |
| **Database** | SQLite (Default / Development), PostgreSQL-ready |
| **Testing** | Django TestCase & Client (44 Passing Automated Tests) |

---

## 📁 Project Structure

```
careerpilot/
├── config/
│   ├── accounts/             # CustomUser model, RBAC decorators, clean email backend, auth views
│   ├── recruiters/           # Recruiter profiles, job postings, candidate ranking ATS
│   ├── students/             # Student profiles, job discovery, application workflow
│   ├── resumes/              # PDF resume upload, validation, and storage
│   ├── ai_engine/            # Modular ATS services, skill taxonomies, mock interviews, roadmap
│   │   ├── data/             # Skill categories, role taxonomies, interview question banks
│   │   └── services/         # ATS analyzer and mock interview evaluation services
│   ├── jobs/                 # JobApplication model tracking AI match scores
│   ├── dashboard/            # Role-routed home & platform admin dashboard
│   ├── templates/            # Bootstrap 5.3 UI templates
│   ├── static/               # CSS stylesheets, interactive JS, and SVG assets
│   ├── manage.py             # Django management entrypoint
│   ├── requirements.txt      # Project dependencies
│   ├── .env.example          # Sample environment variables
│   └── .gitignore            # Git exclusion rules
```

---

## 🚀 Getting Started

### Prerequisites
* **Python 3.10+** (Tested on Python 3.13)
* **pip** and **virtualenv**

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd <repository-folder>
```

### 2. Create and Activate Virtual Environment
```bash
# macOS / Linux
python3 -m venv envs
source envs/bin/activate

# Windows
python -m venv envs
envs\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
Create a `.env` file in the project directory (or use `.env.example` as a template):
```bash
cp .env.example .env
```

### 5. Apply Database Migrations
```bash
python manage.py migrate
```

### 6. Create Superuser (Admin)
```bash
python manage.py createsuperuser
```

### 7. Run the Development Server
```bash
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

---

## 🧪 Running Automated Tests

CareerPilot AI includes a comprehensive test suite covering authentication, RBAC authorization, resume PDF validation, job search filtering, and recruiter status updates.

Run all test suites with:
```bash
python manage.py test accounts ai_engine recruiters students resumes dashboard jobs
```

All **44 tests** should pass cleanly:
```
Ran 44 tests in ~24s
OK
```

---

## 📄 License
This project is licensed under the **MIT License**.
