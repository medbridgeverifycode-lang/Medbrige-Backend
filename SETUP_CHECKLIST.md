# MedBridge Backend - Setup Checklist

Follow this checklist step-by-step to get MedBridge running.

## ✅ Pre-Installation Checklist

- [ ] Python 3.12+ installed (`python --version`)
- [ ] PostgreSQL installed and running
- [ ] Command prompt/terminal open in `medbridge-backend` folder

## 📦 Step 1: Install Dependencies

**Option A: Fast Installation (Recommended)**
```bash
install.bat
```

**Option B: From requirements.txt**
```bash
pip install -r requirements.txt
```

**Verify Installation:**
```bash
python -c "import fastapi; print('FastAPI OK')"
```

---

## 🗄️ Step 2: Setup Database

### 2.1: Update .env File

Open `.env` and update:
```env
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/medbridge
JWT_SECRET=replace-with-random-32-character-string
```

**Generate a secure JWT secret:**
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 2.2: Create Database

**Using Command Line:**
```bash
createdb medbridge
```

**Using psql:**
```bash
psql -U postgres
CREATE DATABASE medbridge;
\q
```

**Using pgAdmin:**
1. Right-click "Databases"
2. Create → Database
3. Name: `medbridge`
4. Save

**Verify Connection:**
```bash
psql -U postgres -d medbridge -c "SELECT version();"
```

---

## 🔧 Step 3: Run Migrations

### 3.1: Generate Migration
```bash
alembic revision --autogenerate -m "initial schema"
```

**Expected Output:**
```
Generating ...alembic\versions\xxxxx_initial_schema.py ... done
```

### 3.2: Apply Migration
```bash
alembic upgrade head
```

**Expected Output:**
```
INFO  [alembic.runtime.migration] Running upgrade  -> xxxxx, initial schema
```

### 3.3: Verify Tables Created
```bash
psql -U postgres -d medbridge -c "\dt"
```

**You should see 6 tables:**
- users
- appointments
- consultations
- reports
- symptom_trees
- ai_results

---

## 🤖 Step 4: Seed Chatbot Data

```bash
python seed_symptom_trees.py
```

**Expected Output:**
```
Added: fever
Added: headache
Added: stomach_pain
Added: cold_flu
Added: allergies
Added: breathing_difficulty

Successfully seeded 6 symptom trees!
```

**Verify:**
```bash
psql -U postgres -d medbridge -c "SELECT condition_name FROM symptom_trees;"
```

---

## 🚀 Step 5: Start Server

**Option A: Using Script**
```bash
start.bat
```

**Option B: Direct Command**
```bash
uvicorn main:app --reload
```

**Expected Output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

---

## 🧪 Step 6: Test API

### 6.1: Open Swagger UI

Open browser: http://localhost:8000/docs

You should see the interactive API documentation.

### 6.2: Test Health Endpoint

**Browser:** http://localhost:8000/health

**Expected Response:**
```json
{
  "status": "healthy",
  "api": "MedBridge",
  "version": "1.0.0"
}
```

### 6.3: Create Test User

In Swagger UI:

1. Find `POST /auth/signup`
2. Click "Try it out"
3. Use this payload:
```json
{
  "name": "Test Patient",
  "email": "patient@test.com",
  "password": "test123",
  "role": "patient",
  "phone": "+1234567890"
}
```
4. Click "Execute"
5. Should return `201 Created`

### 6.4: Login

1. Find `POST /auth/login`
2. Click "Try it out"
3. Enter:
   - username: `patient@test.com`
   - password: `test123`
4. Click "Execute"
5. Copy the `access_token` from response

### 6.5: Authorize Swagger

1. Click the "Authorize" button (🔒 icon at top right)
2. Enter: `Bearer YOUR_ACCESS_TOKEN`
3. Click "Authorize"
4. Now you can test protected endpoints!

### 6.6: Test Chatbot

1. Find `GET /chatbot/conditions`
2. Click "Try it out" → "Execute"
3. Should return list of 6 conditions

---

## ✅ Final Verification

All green? You're ready to go!

- [ ] Server starts without errors
- [ ] http://localhost:8000/docs loads
- [ ] Health endpoint returns success
- [ ] Can create user account
- [ ] Can login and get token
- [ ] Chatbot conditions endpoint works

---

## 🐛 Troubleshooting

### Error: "No module named 'dotenv'"
**Fix:**
```bash
pip install python-dotenv
```

### Error: "could not connect to server"
**Fix:**
1. Check PostgreSQL is running: `pg_isready`
2. Verify credentials in `.env`
3. Check database exists: `psql -l`

### Error: "UNIQUE constraint failed: users.email"
**Fix:** Email already registered, use different email or reset database:
```bash
psql -U postgres -d medbridge -c "DELETE FROM users WHERE email='test@test.com';"
```

### Error: "Can't locate revision identified by"
**Fix:** Delete old migrations and regenerate:
```bash
del alembic\versions\*.py
alembic revision --autogenerate -m "initial"
alembic upgrade head
```

### Server won't start
**Fix:**
1. Check you're in the right directory: `dir` should show `main.py`
2. Activate virtual environment if using one
3. Check port 8000 isn't already in use

---

## 📊 Database Schema Overview

```
users (patients & doctors)
  ↓
appointments (booking system)
  ↓
consultations (doctor or AI)
  ↓
  ├─→ reports (uploaded files)
  └─→ ai_results (chatbot outcomes)

symptom_trees (chatbot decision trees)
```

---

## 🎯 Next Steps

1. Create a doctor account (with specialization)
2. As patient, browse doctors: `GET /users/doctors`
3. Book an appointment: `POST /appointments/`
4. As doctor, accept appointment: `PUT /appointments/{id}/accept`
5. Complete appointment: `PUT /appointments/{id}/complete`
6. Try the chatbot: `GET /chatbot/tree/fever`

---

## 📚 Additional Resources

- Full API Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- README.md - Complete documentation
- QUICKSTART.md - Detailed guide

Happy coding! 🚀
