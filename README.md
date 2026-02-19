# Authentication-Authorization_FastAPI

# 🚀 FastAPI Authentication API

A production-style authentication API built using **FastAPI**, **PostgreSQL**, **SQLAlchemy**, and **JWT Authentication**.

This project demonstrates:

- User Registration
- Secure Password Hashing (bcrypt)
- JWT Token Authentication
- Role-Based Access Control (Admin/User)
- PostgreSQL Database Integration
- Dependency Injection in FastAPI

---

## 📌 Tech Stack

- FastAPI
- PostgreSQL
- SQLAlchemy ORM
- JWT (python-jose)
- Passlib (bcrypt)
- Uvicorn

---

## 📂 Features

- Register new users
- Secure login with JWT
- Protected routes
- Admin-only endpoint
- Database-backed authentication system

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/fastapi-auth.git
cd fastapi-auth
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv myenv
```

Activate environment:

**Windows**
```bash
myenv\Scripts\activate
```

**Mac/Linux**
```bash
source myenv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary passlib[bcrypt] python-jose[cryptography]
```

---

### 4️⃣ Create PostgreSQL Database

Open PostgreSQL (psql or pgAdmin) and run:

```sql
CREATE DATABASE users;
```

---

### 5️⃣ Update Database URL

Inside your `main.py`, update:

```python
db_url = "postgresql://postgres:YOUR_PASSWORD@localhost:5432/users"
```

---

### 6️⃣ Run Application

```bash
uvicorn main:app --reload
```

Open Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

## 🔐 API Endpoints

### 📝 Register
**POST** `/register`

Body:
```json
{
  "username": "keerthi",
  "password": "pass@123"
}
```

---

### 🔑 Login
**POST** `/login`

Form Data:
- username
- password

Response:
```json
{
  "access_token": "JWT_TOKEN",
  "token_type": "bearer"
}
```

---

### 👤 Get Current User
**GET** `/user`

Header required:
```
Authorization: Bearer <token>
```

---

### 🛡 Admin Only Endpoint
**GET** `/admin-only`

Accessible only if role = `admin`.

---

## 🗄 Database Schema

### Users Table

| Column | Type | Description |
|--------|------|------------|
| id | Integer | Primary Key |
| username | String | Unique |
| hashed_password | String | Encrypted password |
| role | String | user/admin |

---

## 🔄 Authentication Flow

1. User registers
2. Password is hashed using bcrypt
3. User logs in
4. JWT token is generated
5. Token must be sent in Authorization header
6. Protected routes validate token
7. Role-based access control enforced

---

## 🧠 Key Concepts Used

- OAuth2PasswordBearer
- JWT Encoding & Decoding
- Password Hashing
- SQLAlchemy ORM
- Dependency Injection
- Role-Based Authorization

---

## 🚀 Future Improvements

- Refresh Tokens
- Alembic Migrations
- Docker Support
- Environment Variables (.env)
- Unit Testing (pytest)
- Deployment to Cloud (AWS/GCP/Azure)

---

## 👨‍💻 Author

Keerthi  
FastAPI | PostgreSQL | Backend Development

---
