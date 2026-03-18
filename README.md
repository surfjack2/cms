# Certification Assessment CMS

Security-Oriented Backend CMS Prototype

Certification Assessment CMS는 인증 평가 항목을 관리하고 변경 이력을 기록하기 위한 Backend CMS 프로토타입이다.

본 프로젝트는 보안 중심 Backend 설계를 목표로 하며 다음과 같은 구조를 구현한다.

Authentication  
JWT 기반 사용자 인증

Authorization  
RBAC 기반 권한 관리

Audit Logging  
데이터 변경 이력 기록

ORM  
SQLAlchemy 기반 데이터 모델 관리

API Server  
FastAPI 기반 REST API 구조


주요 기능

- JWT 기반 사용자 인증
- RBAC 기반 권한 관리
- Entity 데이터 관리 API
- Audit Log 기반 변경 이력 기록
- FastAPI REST API 구조


기술 스택

Language  
Python

Backend  
FastAPI

Database  
SQLite

ORM  
SQLAlchemy

Authentication  
JWT (python-jose)

Password Security  
passlib[bcrypt]

API Test  
Swagger / OpenAPI


프로젝트 구조

cms

app.py  
database.py  
requirements.txt  

docs/  
dependencies/  
models/  
routers/  
schemas/  
utils/


실행 방법

가상환경 생성

python3 -m venv venv

가상환경 활성화

source venv/bin/activate

패키지 설치

pip install -r requirements.txt

서버 실행

uvicorn app:app --reload


브라우저 접속

http://127.0.0.1:8000/docs


API 목록

/login  
/register  
/entities

# NOTICE

Some implementation details have been removed from this public repository.
This project is shared for architecture and design demonstration purposes.

GitHub Repository

https://github.com/surfjack2/cms
