# MedBridge Backend API

A complete telemedicine backend built with FastAPI, featuring patient/doctor authentication, appointment booking, AI chatbot, and file uploads.

## Features

- **Authentication**: JWT-based auth for patients and doctors
- **Appointments**: Full booking lifecycle (create, accept, reject, cancel, complete)
- **Consultations**: Track both doctor and AI consultations
- **File Uploads**: Support for patient reports and doctor prescriptions
- **AI Chatbot**: Rule-based symptom assessment with 6 conditions
- **Role-Based Access**: Secure endpoints based on user roles

## Video Consultations

The system includes built-in video calling capabilities powered by **Jitsi Meet**.

1.  **Automatic Link Generation**: When a doctor accepts an appointment, if they do not provide a custom meeting link (e.g., Zoom/Google Meet), the system automatically generates a unique Jitsi Meet URL.
2.  **Format**: `https://meet.jit.si/medbridge-{appointment_id}`
3.  **Access**: The link is stored in the appointment record and becomes visible to both the patient and doctor upon acceptance.

### Doctor Notes
During or after the video consultation, doctors can take notes:
- **Auto-save (PATCH)**: The frontend can periodically call `PATCH /consultations/{id}/notes` to save notes in real-time without blocking.
- **Final Save (PUT)**: When the consultation is complete, `PUT /consultations/{id}/notes` finalizes the record.
- **Timing**: Notes are linked to the *consultation* record, which is created when the appointment is marked as "completed". However, to allow note-taking *during* the call, the frontend should ideally create the consultation record or allow draft notes associated with the appointment ID (current backend implementation requires a `consultation_id` for notes).

### Frontend Implementation Guide
To support "live" note-taking, the frontend should implement a **Split Screen Layout**:

1.  **Left Panel (Video)**: Embed the Jitsi Meet call using an iframe or Jitsi React SDK.
2.  **Right Panel (Notes)**: An **optional** (collapsible) text area for the doctor to type notes.
    - **Toggle Button**: Add a "Take Notes" button to show/hide this panel so the video can be full-width if desired.
    - **On Keyup/Blur**: Trigger `PATCH /consultations/{id}/notes` to auto-save.
    - **Initial Load**: Fetch existing notes via `GET /consultations/{id}`.




## Tech Stack

- Python 3.12+
- FastAPI
- SQLAlchemy 2.0
- PostgreSQL
- Alembic (migrations)
- JWT Authentication

## Setup

### 1. Create Virtual Environment

```bash
cd medbridge-backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

Edit `.env` file with your settings:

```env
DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/medbridge
JWT_SECRET=your-super-secret-key-change-this-in-production
JWT_ALGORITHM=HS256
JWT_EXPIRY_HOURS=24
MAX_FILE_SIZE_MB=10
```

### 4. Create Database

```bash
# Create PostgreSQL database
createdb medbridge

# Or using psql
psql -U postgres -c "CREATE DATABASE medbridge;"
```

### 5. Run Migrations

```bash
# Generate migration
alembic revision --autogenerate -m "initial"

# Apply migration
alembic upgrade head
```

### 6. Seed Symptom Trees

```bash
python seed_symptom_trees.py
```

### 7. Run Server

```bash
# Development
uvicorn main:app --reload

# Production
uvicorn main:app --host 0.0.0.0 --port 8000
```

## API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API Endpoints

### Authentication (`/auth`)
| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/auth/signup` | No | Register new user |
| POST | `/auth/login` | No | Login, returns JWT |
| GET | `/auth/me` | Yes | Get current user profile |

### Users (`/users`)
| Method | Endpoint | Auth | Roles | Description |
|--------|----------|------|-------|-------------|
| GET | `/users/doctors` | Yes | patient | List all doctors |
| GET | `/users/{user_id}` | Yes | any | Get user profile |
| PUT | `/users/me` | Yes | any | Update own profile |

### Appointments (`/appointments`)
| Method | Endpoint | Auth | Roles | Description |
|--------|----------|------|-------|-------------|
| POST | `/appointments/` | Yes | patient | Create appointment |
| GET | `/appointments/my` | Yes | any | List own appointments |
| GET | `/appointments/{id}` | Yes | any | Get appointment detail |
| PUT | `/appointments/{id}/accept` | Yes | doctor | Accept appointment |
| PUT | `/appointments/{id}/reject` | Yes | doctor | Reject appointment |
| PUT | `/appointments/{id}/cancel` | Yes | patient | Cancel appointment |
| PUT | `/appointments/{id}/complete` | Yes | doctor | Complete appointment |

### Consultations (`/consultations`)
| Method | Endpoint | Auth | Roles | Description |
|--------|----------|------|-------|-------------|
| GET | `/consultations/my` | Yes | any | List own consultations |
| GET | `/consultations/{id}` | Yes | any | Get consultation detail |
| PUT | `/consultations/{id}/notes` | Yes | doctor | Add doctor notes |

### Reports (`/reports`)
| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/reports/upload` | Yes | Upload file (report/prescription) |
| GET | `/reports/consultation/{id}` | Yes | List files for consultation |
| GET | `/reports/download/{id}` | Yes | Download file |

### Chatbot (`/chatbot`)
| Method | Endpoint | Auth | Roles | Description |
|--------|----------|------|-------|-------------|
| GET | `/chatbot/conditions` | Yes | patient | List available conditions |
| GET | `/chatbot/tree/{name}` | Yes | patient | Get decision tree |
| POST | `/chatbot/result` | Yes | patient | Submit chatbot result |

### AI Results (`/ai-results`)
| Method | Endpoint | Auth | Roles | Description |
|--------|----------|------|-------|-------------|
| GET | `/ai-results/my` | Yes | patient | List own AI results |
| GET | `/ai-results/{id}` | Yes | any | Get AI result detail |

## Chatbot Conditions

The AI chatbot supports 6 conditions:
1. **Fever** - Temperature assessment
2. **Headache** - Location and severity analysis
3. **Stomach Pain** - Abdominal pain evaluation
4. **Cold/Flu** - Respiratory symptom assessment
5. **Allergies** - Allergy symptom evaluation
6. **Breathing Difficulty** - Respiratory distress assessment

Each condition has a 4-6 question deep decision tree with severity levels (mild, moderate, severe).

## Project Structure

```
medbridge-backend/
├── main.py                 # FastAPI app entry point
├── .env                    # Environment variables
├── requirements.txt        # Python dependencies
├── alembic.ini            # Alembic configuration
├── seed_symptom_trees.py  # Database seeding script
├── alembic/               # Database migrations
├── uploads/               # File storage
│   ├── reports/
│   └── prescriptions/
├── database/              # Database configuration
├── models/                # SQLAlchemy models
├── schemas/               # Pydantic schemas
├── crud/                  # Database operations
├── routers/               # API endpoints
├── services/              # Business logic
├── utils/                 # Utilities
└── data/                  # Symptom tree data
```

## License

MIT
