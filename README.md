# 🚗 Car Rental System — REST API

A full-featured Car Rental System REST API built with **Django 6.0** and **Django REST Framework**.

---

## 📋 Project Overview

This API powers a car rental web application, providing endpoints for user authentication, car browsing & management, and rental bookings — all behind a versioned (`/api/v1/`) URL namespace.

---

## 🛠 Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.12+ |
| Framework | Django 6.0.3 |
| API Layer | Django REST Framework 3.17 |
| Auth | SimpleJWT (Bearer tokens) |
| Database | SQLite (default) |
| Filtering | django-filter |
| CORS | django-cors-headers |
| Docs | drf-spectacular (OpenAPI 3 / Swagger UI / ReDoc) |
| Images | Pillow |
| Config | python-decouple (.env) |

---

## 📁 Project Structure

```
rent-car-n73/
│
├── core/                        # Django project config
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── apps/
│   ├── urls/
│   │   └── v1.py                # Central v1 API router
│   │
│   ├── users/                   # Auth & user management
│   │   ├── models.py
│   │   ├── views.py             # Register, Login, Logout, Profile, Password Reset
│   │   ├── serializers.py
│   │   ├── urls/v1.py
│   │   └── admin.py
│   │
│   ├── cars/                    # Car & category management
│   │   ├── models.py            # Category, Car
│   │   ├── views.py             # CarViewSet, CategoryListAPIView
│   │   ├── serializers.py
│   │   ├── urls/v1.py
│   │   └── admin.py
│   │
│   └── orders/                  # Rental bookings
│       ├── models.py            # Order
│       ├── views.py             # ListCreate, Detail, Cancel, Return
│       ├── serializers.py
│       ├── urls/v1.py
│       └── admin.py
│
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository
```bash
git clone <repo-url>
cd rent-car-n73
```

### 2. Create & activate a virtual environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
```bash
cp .env .env
# Edit .env with your actual values
```

### 5. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create a superuser
```bash
python manage.py createsuperuser
```

### 7. Run the development server
```bash
python manage.py runserver
```

---

## 🔑 Environment Variables

| Variable | Description | Default |
|---|---|---|
| `SECRET_KEY` | Django secret key | *(insecure default)* |
| `DEBUG` | Debug mode | `True` |
| `ALLOWED_HOSTS` | Comma-separated hosts | `*` |
| `CORS_ALLOW_ALL` | Allow all CORS origins | `True` |
| `CORS_ALLOWED_ORIGINS` | Comma-separated origins | `http://localhost:3000,...` |

---

## 📡 API Endpoints

Base URL: `/api/v1/`

### 🔐 Auth — `/api/v1/users/`

| Method | Endpoint | Description | Auth |
|---|---|---|---|
| POST | `/users/register/` | Register a new user | ❌ |
| POST | `/users/login/` | Login & get JWT tokens | ❌ |
| POST | `/users/logout/` | Blacklist refresh token | ✅ |
| GET | `/users/profile/` | Get current user profile | ✅ |
| PUT/PATCH | `/users/profile/` | Update current user profile | ✅ |
| POST | `/users/password-reset/` | Request password reset email | ❌ |
| POST | `/users/password-reset/confirm/` | Confirm password reset | ❌ |

### 🚗 Cars — `/api/v1/cars/`

| Method | Endpoint | Description | Auth |
|---|---|---|---|
| GET | `/cars/` | List all cars (filterable) | ❌ |
| GET | `/cars/<id>/` | Get car details | ❌ |
| POST | `/cars/create/` | Create a new car | ✅ Admin |
| PUT/PATCH | `/cars/<id>/update/` | Update a car | ✅ Admin |
| DELETE | `/cars/<id>/delete/` | Delete a car | ✅ Admin |
| GET | `/cars/categories/` | List all categories | ❌ |

### 📦 Rentals (Orders) — `/api/v1/orders/`

| Method | Endpoint | Description | Auth |
|---|---|---|---|
| GET | `/orders/` | List user's orders | ✅ |
| POST | `/orders/create/` | Create a rental booking | ✅ |
| GET | `/orders/<id>/` | Get order details | ✅ Owner |
| POST | `/orders/<id>/cancel/` | Cancel an order | ✅ Owner |
| POST | `/orders/<id>/return/` | Return a rented car | ✅ Owner |

### 📄 API Documentation

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/schema/` | OpenAPI 3.0 schema (JSON/YAML) |
| GET | `/api/docs/` | Swagger UI |
| GET | `/api/redoc/` | ReDoc UI |

---

## ▶️ How to Run

```bash
# Development
python manage.py runserver

# With a custom port
python manage.py runserver 0.0.0.0:8080

# Run tests
python manage.py test

# Generate OpenAPI schema file
python manage.py spectacular --file schema.yml
```

Visit:
- **API Root**: http://127.0.0.1:8000/api/v1/
- **Swagger UI**: http://127.0.0.1:8000/api/docs/
- **ReDoc**: http://127.0.0.1:8000/api/redoc/
- **Django Admin**: http://127.0.0.1:8000/admin/

---

## 📜 License

This project is for educational / portfolio purposes.
