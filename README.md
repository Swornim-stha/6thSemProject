# 📚 BookAI — Intelligent Book Recommendation System

A full-stack book recommendation system with AI-powered suggestions using TF-IDF and Cosine Similarity.

## Tech Stack

- **Frontend:** React.js + Vite
- **Backend:** Python Flask + Flask-JWT-Extended
- **Database:** SQLite
- **AI Engine:** TF-IDF + Cosine Similarity (scikit-learn)

## Quick Start

### 1. Setup Backend

cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 seed_admin.py
python3 seed_books.py

### 2. Setup Frontend

cd frontend
npm install

### 3. Run Everything

From the project root:
./run.sh

## Default Accounts

| Role  | Email           | Password |
| ----- | --------------- | -------- |
| Admin | admin@books.com | admin123 |
| User  | test@test.com   | test123  |

## Features

- 1000 books across 10 genres
- TF-IDF + Cosine Similarity recommendations
- JWT authentication
- Admin: add, edit, delete books
- Search, filter, sort, pagination
- Responsive dark UI

```

---

## ✅ Final Checklist — Test Everything

Run through this list:
```

□ Register a new account
□ Login as user → redirects to Home
□ Login as admin → redirects to Admin Dashboard
□ Home page shows top rated + personalized books
□ Click a genre pill → Browse filters by genre
□ Browse page search works
□ Browse pagination works
□ Click a book → Book Detail page loads
□ Book Detail shows AI recommendations with % match
□ Go Back button works
□ Admin: Add a new book
□ Admin: Edit a book
□ Admin: Delete a book
□ Admin: Search books in table
□ Logout works
□ Visiting /admin as regular user redirects to Home

```

---

## 🎉 Your BookAI System is Complete!

### Full Architecture Summary:
```

User → React Frontend (port 5173)
↓ Axios + JWT
Flask Backend (port 5000)
↓ SQLAlchemy
SQLite Database
↓ scikit-learn
TF-IDF Recommendation Engine
lsof -ti:5173 | xargs kill -9
lsof -ti:5174 | xargs kill -9
lsof -ti:5175 | xargs kill -9
