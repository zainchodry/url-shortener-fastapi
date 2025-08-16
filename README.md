
# URL Shortener & Analytics API 🚀

A production-ready **FastAPI-based URL Shortener** with authentication, JWT security, and detailed click analytics.  
Users can shorten URLs, manage their links, and track clicks (time, IP, device info).

---

## ✨ Features

- 🔒 **JWT Authentication** – Secure login & protected routes  
- 🔗 **Shorten URLs** – Generate unique short codes for long URLs  
- 📊 **Analytics** – Track total clicks + detailed click logs (IP, timestamp)  
- 👤 **User Ownership** – Each URL belongs to a registered user  
- 📡 **REST API** – Fully tested with Postman  
- ⚡ **FastAPI + SQLAlchemy** – High performance, async-ready  

---

## 🛠 Tech Stack

- **Backend**: FastAPI  
- **Database**: PostgreSQL (can use SQLite for local dev)  
- **ORM**: SQLAlchemy  
- **Authentication**: JWT (JSON Web Tokens)  
- **Migrations**: Alembic  
- **Testing**: Pytest + Postman  

---

## 📂 Project Structure

```
app/
├── main.py              # Entry point
├── models.py            # SQLAlchemy models (User, ShortURL, Click)
├── schemas.py           # Pydantic schemas
├── database.py          # DB connection + session
├── utils/
│   └── jwt_handler.py   # JWT helper functions
├── routes/
│   ├── auth.py          # Register, login, JWT
│   ├── shortener.py     # Create & manage short URLs
│   └── analytics.py     # Analytics endpoints
```

---

## ⚙️ Installation

### 1️⃣ Clone Repo
```bash
git clone https://github.com/zainchodry/url-shortener-fastapi.git
cd url-shortener-fastapi
```

### 2️⃣ Create Virtual Env
```bash
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Setup Environment
Create `.env` file:
```ini
DATABASE_URL=postgresql://user:password@localhost/urlshortener
SECRET_KEY=your_jwt_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

## ▶️ Run Server
```bash
uvicorn app.main:app --reload
```

Visit: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) 🚀

---

## 📌 API Endpoints

### Auth
- `POST /auth/register` → Register new user  
- `POST /auth/login` → Login (returns JWT)  

### URL Shortener
- `POST /shortener/` → Create short URL  
- `GET /shortener/{short_code}` → Redirect to original URL  

### Analytics
- `GET /analytics/{short_code}` → View analytics (JWT required)  

---

## 📊 Example Analytics Response
```json
{
  "short_code": "abc123",
  "original_url": "https://google.com",
  "total_clicks": 5,
  "clicks": [
    {"ip": "127.0.0.1", "timestamp": "2025-08-16T12:00:00"}
  ]
}
```

---

## ✅ Testing
```bash
pytest -v
```

---

## 🤝 Contributing
Pull requests are welcome! For major changes, open an issue first.  

---

## 📜 License
[MIT License](LICENSE)