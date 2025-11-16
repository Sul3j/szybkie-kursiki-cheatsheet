# Quick Courses Cheatsheet

Mobile PWA (Ionic + Angular) with FastAPI backend, PostgreSQL, and a full Admin Panel for content management.

## Project Description

A cross-platform **PWA** application that works on both mobile and desktop devices, serving as an **interactive cheatsheet** for various technologies (Python, Linux, JS, PostgreSQL, etc.).

### Project Components:

- **User Frontend (Ionic + Angular)** — fast, mobile PWA
- **Admin Frontend (Angular + Ionic)** — content management panel
- **Backend FastAPI** — API + JWT authentication + CRUD
- **PostgreSQL** — database
- **Docker + Docker Compose** — complete environment

## Project Structure

```
szybkie-kursiki-cheatsheet/
├─ client/          # Ionic + Angular — user application
├─ admin/           # Admin Panel — Angular + Ionic SPA
├─ server/          # FastAPI backend
├─ docker-compose.yml
├─ .env.example
└─ README.md
```

## Requirements

- Docker
- Docker Compose
- Node.js 18+ (for local development)
- Python 3.11+ (for local development)

## Installation and Running

### 1. Copy the environment configuration file

```bash
cp .env.example .env
```

### 2. Start the project using Docker Compose

```bash
docker-compose up --build
```

### 3. Access the applications

- **User Application:** http://localhost:8100
- **Admin Panel:** http://localhost:8200
- **API Backend:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs

## Local Development

### Backend

```bash
cd server
poetry install
poetry run uvicorn app.main:app --reload
```

### Client

```bash
cd client
npm install
npm start
```

### Admin Panel

```bash
cd admin
npm install
npm start
```

## Database Migrations

```bash
cd server
poetry run alembic upgrade head
```

## Tests

### Backend

```bash
cd server
poetry run pytest
```

### Frontend

```bash
cd client
npm test
```

## Features

### User Application
- Technology icons grid
- Technology and topic search
- Content display with code examples (syntax highlighting)
- Copy to clipboard
- PWA - offline functionality

### Admin Panel
- JWT authentication
- Dashboard with statistics
- Technology management (CRUD)
- Topic management (CRUD)
- Code example management (CRUD)
- Icon upload
- JSON data import/export

## License

MIT
