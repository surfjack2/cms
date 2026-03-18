# Certification Assessment CMS v9

Security-Centric Certification Control Management System

## Features
- JWT Authentication
- Role-Based Access Control (RBAC)
- Audit Logging with Before/After/Diff Tracking
- INSERT-only Audit Integrity Policy

## Quick Start

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload

Swagger:
http://localhost:8000/docs
