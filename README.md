## Quick Start

### 1. Setup Backend

cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 seed_admin.py
python3 seed_books.py (In venv)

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

For links you can search
1984 George Orwell
To Kill a Mockingbird
It will redirect you to open sources site to read books

Ignore this this is to kill SQL for me when I am working with multiple project

```
lsof -ti:5173 | xargs kill -9
lsof -ti:5174 | xargs kill -9
lsof -ti:5175 | xargs kill -9
```
