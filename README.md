# 🌾 Smart Agriculture Backend (SIH 2024)

FastAPI + PostgreSQL + Docker + JWT Authentication

## 🚀 Features

* Farmer registration & login
* Field creation & listing
* Crop record management
* Secure JWT authentication
* PostgreSQL + Docker orchestration
* Swagger UI for API testing

---

## 📦 Tech Stack

* FastAPI
* PostgreSQL
* SQLAlchemy ORM
* Alembic
* Docker & Docker Compose
* Pydantic Settings
* JWT Authentication

---

## 🛠 How to Run (Docker)

```bash
docker compose up --build
```

Swagger URL:

```
http://localhost:8000/docs
```

---

## 🔐 Authentication Flow

1. Register Farmer
2. Login to get JWT token
3. Click **Authorize 🔒** in Swagger
4. Paste token as:

   ```
   Bearer <your_token_here>
   ```
5. Call protected APIs (fields, crops, etc.)

---

## 📸 API Demo Screenshots

(Add your Swagger screenshots here)

1. Login API Success
2. Create Field
3. Get All Fields

---

## 📝 Environment Variables (.env)

```
DATABASE_URL=postgresql://sihuser:sihpass@sih-postgres:5432/sihdb
SECRET_KEY=supersecretkey123
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
PROJECT_NAME=SIH_Backend
```

---

## 🧪 Testing Instructions

* Open Swagger: [http://localhost:8000/docs](http://localhost:8000/docs)
* Test each API using **Try it out**
* Authorize before calling secure APIs
* You may also test using Postman

---

## ✅ Status

Backend fully functional ✔
Docker + DB working ✔
All major APIs tested ✔

---

### 🎉 Ready for SIH Final Round!
