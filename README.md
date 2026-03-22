# 🛒 E-Commerce API (FastAPI)

## 📌 Description

A fully functional e-commerce backend built using FastAPI.
This project handles products, categories, carts, orders, users, and reviews with proper database relationships and migrations.

---

## 🚀 Features

* User authentication (JWT)
* Product management
* Category system (with relationships)
* Cart functionality
* Order processing
* Product reviews
* Database migrations using Alembic

---

## 🛠 Tech Stack

* FastAPI
* PostgreSQL 
* SQLAlchemy (Async)
* Alembic
* Pydantic
* JWT Authentication

---

## ⚙️ Installation

```bash
git clone https://github.com/m-refaat-dev/e-commerce.git
cd e-commerce
python -m venv env
env\Scripts\activate   # on Windows
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
DATABASE_URL=your_database_url
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

## 🧪 Run the App

```bash
uvicorn app.main:app --reload
```

Visit:

* Swagger UI → http://127.0.0.1:8000/docs

---

## 📂 Project Structure

```
app/
├── models/
├── schemas/
├── routers/
├── services/
├── core/
├── db/
```

---

## 📬 API Endpoints (Examples)

* `POST /auth/sidn-up`
* `POST /auth/login`
* `GET /products`
* `POST /orders`
* `POST /reviews`
* `post /category`

---

![App Screenshot](127.0.0.1_8000_docs.png)

## 📈 Future Improvements

* Add caching (Redis)
* Payment integration (Stripe)
* Admin dashboard
* Docker support

---

## 👨‍💻 Author

Mostafa
