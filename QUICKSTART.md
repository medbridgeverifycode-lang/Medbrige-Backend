# MedBridge Backend - Quick Start Guide

## Prerequisites

1. **Python 3.12+** installed
2. **PostgreSQL** installed and running
3. **Git** (optional)

## Step-by-Step Setup

### 1. Install Dependencies

```bash
# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install packages
pip install -r requirements.txt
```

### 2. Configure Database

Edit `.env` file with your PostgreSQL credentials:

```env
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/medbridge
JWT_SECRET=change-this-to-a-random-secret-key
JWT_ALGORITHM=HS256
JWT_EXPIRY_HOURS=24
MAX_FILE_SIZE_MB=10
```

### 3. Create Database

**Option A: Using psql**
```bash
psql -U postgres
CREATE DATABASE medbridge;
\q
```

**Option B: Using pgAdmin**
- Right-click Databases → Create → Database
- Name: medbridge
- Click Save

### 4. Run Migrations

```bash
# Generate initial migration
alembic revision --autogenerate -m "initial schema"

# Apply migrations
alembic upgrade head
```

**Troubleshooting**: If you get "Can't locate revision identified by 'xxx'", delete `alembic/versions/*.py` files and try again.

### 5. Seed Chatbot Data

```bash
python seed_symptom_trees.py
```

This will add 6 symptom assessment trees to the database.

### 6. Start Server

**Option A: Using start script**
```bash
start.bat  # Windows
# ./start.sh  # Linux/Mac
```

**Option B: Directly**
```bash
uvicorn main:app --reload
```

### 7. Test API

Open your browser:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## First API Calls

### 1. Register a Patient

```bash
POST http://localhost:8000/auth/signup
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "password123",
  "role": "patient",
  "phone": "+1234567890"
}
```

### 2. Register a Doctor

```bash
POST http://localhost:8000/auth/signup
Content-Type: application/json

{
  "name": "Dr. Smith",
  "email": "dr.smith@example.com",
  "password": "password123",
  "role": "doctor",
  "specialization": "Cardiology",
  "phone": "+1234567891"
}
```

### 3. Login

```bash
POST http://localhost:8000/auth/login
Content-Type: application/x-www-form-urlencoded

username=john@example.com&password=password123
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 4. Use the Token

Add to all subsequent requests:
```
Authorization: Bearer YOUR_ACCESS_TOKEN
```

## Common Issues

### Issue: `ModuleNotFoundError`
**Solution**: Make sure you activated the virtual environment and installed dependencies:
```bash
venv\Scripts\activate
pip install -r requirements.txt
```

### Issue: `Could not import module "main"`
**Solution**: Make sure you're in the `medbridge-backend` directory:
```bash
cd medbridge-backend
uvicorn main:app --reload
```

### Issue: Database connection error
**Solution**:
1. Check PostgreSQL is running
2. Verify credentials in `.env`
3. Ensure database `medbridge` exists

### Issue: Alembic errors
**Solution**: Delete `alembic/versions/*.py` files and regenerate:
```bash
alembic revision --autogenerate -m "initial"
alembic upgrade head
```

## Development Tips

### View Database Tables

```bash
psql -U postgres -d medbridge
\dt  # List tables
SELECT * FROM users;
\q
```

### Reset Database

```bash
# Drop and recreate
psql -U postgres -c "DROP DATABASE medbridge;"
psql -U postgres -c "CREATE DATABASE medbridge;"

# Re-run migrations
alembic upgrade head
python seed_symptom_trees.py
```

### Check Logs

The FastAPI server shows detailed logs in the terminal. Watch for:
- Request paths
- Status codes
- Error tracebacks

## Next Steps

1. Test all endpoints using Swagger UI at http://localhost:8000/docs
2. Create patient and doctor accounts
3. Book an appointment
4. Test the chatbot with different conditions
5. Upload files to consultations
6. Build your frontend application

## Support

For issues, check:
- README.md for detailed documentation
- API docs at /docs
- PostgreSQL logs
- Python error tracebacks
