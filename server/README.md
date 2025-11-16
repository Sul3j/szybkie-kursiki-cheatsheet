# Szybkie Kursiki Cheatsheet - Backend

Backend API dla aplikacji Szybkie Kursiki Cheatsheet, zbudowany w FastAPI z PostgreSQL.

## Funkcjonalności

- RESTful API dla technologii, tematów i przykładów kodu
- System autoryzacji JWT dla panelu admina
- CRUD operations dla administratorów
- Import/Export danych w formacie JSON
- Upload ikon dla technologii
- Migracje bazy danych z Alembic
- Seed data z przykładowymi technologiami

## Technologie

- **FastAPI** - nowoczesny framework do budowy API
- **SQLAlchemy** - ORM dla PostgreSQL
- **Alembic** - migracje bazy danych
- **Pydantic** - walidacja danych
- **JWT** - autoryzacja administratorów
- **PostgreSQL** - baza danych

## Instalacja i uruchomienie

### Lokalne uruchomienie (bez Docker)

1. Zainstaluj zależności:
```bash
cd server
pip install -r requirements.txt
```

2. Ustaw zmienne środowiskowe:
```bash
export POSTGRES_USER=cheatsheet
export POSTGRES_PASSWORD=changeme
export POSTGRES_DB=cheatsheet
export DB_HOST=localhost
export DB_PORT=5432
export JWT_SECRET=supersecretkey
export JWT_EXPIRE_MINUTES=1440
```

3. Uruchom PostgreSQL (jeśli nie jest uruchomiony)

4. Wykonaj migracje:
```bash
alembic upgrade head
```

5. Załaduj przykładowe dane:
```bash
python -m app.seed
```

6. Uruchom serwer:
```bash
uvicorn app.main:app --reload
```

API będzie dostępne pod adresem: http://localhost:8000

### Uruchomienie z Docker Compose

Zobacz główny README.md w katalogu głównym projektu.

## Struktura projektu

```
server/
├── app/
│   ├── api/
│   │   └── v1/
│   │       ├── techs.py          # Endpointy technologii
│   │       ├── topics.py         # Endpointy tematów
│   │       ├── examples.py       # Endpointy przykładów
│   │       ├── admin_auth.py     # Autoryzacja admina
│   │       └── admin_crud.py     # CRUD dla admina
│   ├── main.py                   # Główna aplikacja FastAPI
│   ├── models.py                 # Modele SQLAlchemy
│   ├── schemas.py                # Schematy Pydantic
│   ├── crud.py                   # Operacje CRUD (publiczne)
│   ├── admin_crud.py             # Operacje CRUD (admin)
│   ├── db.py                     # Konfiguracja bazy danych
│   ├── auth.py                   # System autoryzacji JWT
│   └── seed.py                   # Skrypt seed data
├── alembic/                      # Migracje Alembic
├── Dockerfile
├── requirements.txt
└── pyproject.toml
```

## API Endpoints

### Publiczne endpointy

#### Technologie
- `GET /api/v1/technologies` - Lista technologii (z wyszukiwaniem i paginacją)
- `GET /api/v1/technologies/{id}` - Szczegóły technologii z tematami
- `GET /api/v1/technologies/slug/{slug}` - Technologia po slug

#### Tematy
- `GET /api/v1/topics` - Lista tematów (z filtrowaniem i wyszukiwaniem)
- `GET /api/v1/topics/{id}` - Szczegóły tematu z przykładami

#### Przykłady
- `GET /api/v1/examples` - Lista przykładów (z filtrowaniem)
- `GET /api/v1/examples/{id}` - Szczegóły przykładu

### Endpointy admina (wymagana autoryzacja)

#### Autoryzacja
- `POST /api/v1/auth/login` - Logowanie (zwraca JWT token)
- `GET /api/v1/auth/me` - Pobranie danych zalogowanego użytkownika

Domyślne dane logowania:
- Username: `admin`
- Password: `admin123`

#### CRUD Technologii
- `POST /api/v1/admin/technologies` - Tworzenie technologii
- `PUT /api/v1/admin/technologies/{id}` - Aktualizacja technologii
- `DELETE /api/v1/admin/technologies/{id}` - Usunięcie technologii

#### CRUD Tematów
- `POST /api/v1/admin/topics` - Tworzenie tematu
- `PUT /api/v1/admin/topics/{id}` - Aktualizacja tematu
- `DELETE /api/v1/admin/topics/{id}` - Usunięcie tematu

#### CRUD Przykładów
- `POST /api/v1/admin/examples` - Tworzenie przykładu
- `PUT /api/v1/admin/examples/{id}` - Aktualizacja przykładu
- `DELETE /api/v1/admin/examples/{id}` - Usunięcie przykładu

#### Upload i Import/Export
- `POST /api/v1/admin/upload/icon` - Upload ikony
- `GET /api/v1/admin/export` - Export całej bazy danych do JSON
- `POST /api/v1/admin/import` - Import danych z JSON

## Dokumentacja API

Po uruchomieniu serwera, dokumentacja API dostępna jest pod adresami:
- Swagger UI: http://localhost:8000/api/docs
- ReDoc: http://localhost:8000/api/redoc

## Migracje bazy danych

### Utworzenie nowej migracji
```bash
alembic revision --autogenerate -m "opis migracji"
```

### Wykonanie migracji
```bash
alembic upgrade head
```

### Cofnięcie migracji
```bash
alembic downgrade -1
```

## Seed Data

Projekt zawiera przykładowe dane dla 5 technologii:
- Python (3 tematy, przykłady kodu)
- JavaScript (2 tematy, przykłady kodu)
- Linux (3 tematy, komendy)
- PostgreSQL (2 tematy, zapytania SQL)
- HTML/CSS (3 tematy, przykłady HTML/CSS)

Każda technologia zawiera 2-3 tematy, a każdy temat ma 1-2 przykłady.

## Testy

Uruchomienie testów:
```bash
pytest
```

## Licencja

MIT
