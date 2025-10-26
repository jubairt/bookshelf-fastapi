# 📘 BookShelf FastAPI Project

## 🚀 Overview
This project is a **fully asynchronous RESTful API** built using **FastAPI**, featuring:

- ✅ **JWT Authentication** – Secure user login and route protection  
- ⚡ **Async SQLAlchemy ORM** – Modern, efficient database interaction  
- 📚 **CRUD Operations** – Create, Read, Update, and Delete books  
- ⏱️ **Rate Limiting** – Prevent abuse using `slowapi`  
- 🧩 **Clean Project Structure** – Scalable and maintainable codebase  

This API can serve as a **learning project** or a **production-ready template** for secure FastAPI applications.

---

## 🏗️ Project Structure

📂 Project/
│
├── auth.py # JWT authentication utilities (create & verify tokens)
├── database.py # Async SQLAlchemy engine, session, and base model
├── main.py # Main FastAPI app with routes, rate limiting, CRUD
├── models.py # SQLAlchemy model (Book)
├── schemas.py # Pydantic schemas for validation
└── books.db # SQLite database (auto-created)


---

## ⚙️ Tech Stack

| Component | Technology Used |
|------------|----------------|
| **Backend Framework** | FastAPI |
| **Database** | SQLite (with SQLAlchemy Async ORM) |
| **Authentication** | JWT (JSON Web Token) |
| **Rate Limiting** | SlowAPI |
| **Async Support** | Python’s `async` / `await` |
| **Language** | Python 3.10+ |

---

## 🏁 Conclusion

This project demonstrates how to build a **secure, scalable, and high-performance API** using **FastAPI**, complete with **JWT authentication**, **asynchronous CRUD operations**, and **rate limiting**.  
It combines modern backend best practices — clean architecture, async database handling, and security layers — into one practical, easy-to-understand implementation.

By studying and extending this project, you’ll gain a strong understanding of how professional backend systems are structured, authenticated, and optimized for real-world use.  
It’s a perfect foundation for building larger applications or showcasing your backend development skills.

