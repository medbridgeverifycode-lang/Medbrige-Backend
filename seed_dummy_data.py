"""
Seed demo users, doctors, and sample appointments.

    python init_db.py
    python seed_dummy_data.py
"""
from datetime import datetime, timedelta, timezone

from database.connection import SessionLocal
from models.user import User  # noqa: F401
from models.appointment import Appointment  # noqa: F401
from models.medication import Medication  # noqa: F401
from models.reminder import Reminder  # noqa: F401
from services.auth_service import hash_password

PATIENTS = [
    {
        "email": "patient.demo@medbridge.app",
        "name": "Sara Lane",
        "role": "patient",
        "gender": "Female",
        "age": "28",
        "phone": "+1-555-0100",
    },
    {
        "email": "john.doe@medbridge.app",
        "name": "John Doe",
        "role": "patient",
        "gender": "Male",
        "age": "35",
        "phone": "+1-555-0101",
    },
    {
        "email": "jane.smith@medbridge.app",
        "name": "Jane Smith",
        "role": "patient",
        "gender": "Female",
        "age": "31",
        "phone": "+1-555-0102",
    },
    {
        "email": "alice.wonder@medbridge.app",
        "name": "Alice Wonder",
        "role": "patient",
        "gender": "Female",
        "age": "24",
        "phone": "+1-555-0103",
    },
    {
        "email": "bob.ross@medbridge.app",
        "name": "Bob Ross",
        "role": "patient",
        "gender": "Male",
        "age": "48",
        "phone": "+1-555-0104",
    },
    {
        "email": "charlie.brown@medbridge.app",
        "name": "Charlie Brown",
        "role": "patient",
        "gender": "Male",
        "age": "12",
        "phone": "+1-555-0105",
    },
    {
        "email": "david.miller@medbridge.app",
        "name": "David Miller",
        "role": "patient",
        "gender": "Male",
        "age": "41",
        "phone": "+1-555-0106",
    },
    {
        "email": "emily.davis@medbridge.app",
        "name": "Emily Davis",
        "role": "patient",
        "gender": "Female",
        "age": "29",
        "phone": "+1-555-0107",
    },
    {
        "email": "frank.jones@medbridge.app",
        "name": "Frank Jones",
        "role": "patient",
        "gender": "Male",
        "age": "50",
        "phone": "+1-555-0108",
    },
    {
        "email": "grace.kelly@medbridge.app",
        "name": "Grace Kelly",
        "role": "patient",
        "gender": "Female",
        "age": "27",
        "phone": "+1-555-0109",
    },
]

DOCTORS = [
    {
        "email": "doctor.demo@medbridge.app",
        "name": "Dr. Imran Syahir",
        "role": "doctor",
        "specialization": "General Physician",
        "gender": "Male",
        "age": "52",
        "about": "Experienced general physician focused on patient care, diagnosis and treatment of common illnesses.",
        "rating": 4.8,
        "image_url": "https://i.pravatar.cc/300?img=12",
        "phone": "+1-555-0200",
    },
    {
        "email": "hamza@medbridge.app",
        "name": "Dr. Hamza",
        "role": "doctor",
        "specialization": "Cardiologist",
        "gender": "Male",
        "age": "45",
        "rating": 4.7,
        "about": "Experienced cardiologist with 10+ years of practice in heart care and prevention.",
        "image_url": "https://i.pravatar.cc/300?img=11",
        "phone": "+1-555-0201",
    },
    {
        "email": "ayesha@medbridge.app",
        "name": "Dr. Ayesha",
        "role": "doctor",
        "specialization": "Psychologist",
        "gender": "Female",
        "age": "38",
        "rating": 4.6,
        "about": "Licensed psychologist specializing in anxiety, stress, and behavioral therapy.",
        "image_url": "https://i.pravatar.cc/300?img=32",
        "phone": "+1-555-0202",
    },
    {
        "email": "huzaira@medbridge.app",
        "name": "Dr. Huzaira",
        "role": "doctor",
        "specialization": "Orthopedist",
        "gender": "Male",
        "age": "42",
        "rating": 4.5,
        "about": "Orthopedic specialist focused on joint pain, sports injuries, and rehabilitation.",
        "image_url": "https://i.pravatar.cc/300?img=15",
        "phone": "+1-555-0203",
    },
    {
        "email": "marcus@medbridge.app",
        "name": "Dr. Marcus Horizon",
        "role": "doctor",
        "specialization": "Neurologist",
        "gender": "Male",
        "age": "45",
        "rating": 4.5,
        "about": "Neurologist treating migraines, seizures, and nerve-related conditions.",
        "image_url": "https://i.pravatar.cc/300?img=20",
        "phone": "+1-555-0204",
    },
    {
        "email": "ayesha.noor@medbridge.app",
        "name": "Dr. Ayesha Noor",
        "role": "doctor",
        "specialization": "Dermatologist",
        "gender": "Female",
        "age": "38",
        "rating": 4.7,
        "about": "Dermatologist for skin conditions, allergies, and cosmetic concerns.",
        "image_url": "https://i.pravatar.cc/300?img=25",
        "phone": "+1-555-0205",
    },
    {
        "email": "sarah.noor@medbridge.app",
        "name": "Dr. Sarah Noor",
        "role": "doctor",
        "specialization": "Cardiologist",
        "gender": "Female",
        "age": "39",
        "rating": 4.9,
        "about": "Heart specialist with expertise in cardiovascular diagnostics.",
        "image_url": "https://i.pravatar.cc/300?img=44",
        "phone": "+1-555-0206",
    },
    {
        "email": "john.watson@medbridge.app",
        "name": "Dr. John Watson",
        "role": "doctor",
        "specialization": "Cardiologist",
        "gender": "Male",
        "age": "48",
        "rating": 4.8,
        "about": "Expert in preventive cardiology and clinical heart health assessments.",
        "image_url": "https://i.pravatar.cc/300?img=33",
        "phone": "+1-555-0207",
    },
    {
        "email": "elizabeth.black@medbridge.app",
        "name": "Dr. Elizabeth Black",
        "role": "doctor",
        "specialization": "Neurologist",
        "gender": "Female",
        "age": "41",
        "rating": 4.6,
        "about": "Treats nervous system disorders, memory loss, stroke prevention, and migraines.",
        "image_url": "https://i.pravatar.cc/300?img=40",
        "phone": "+1-555-0208",
    },
    {
        "email": "gregory.house@medbridge.app",
        "name": "Dr. Gregory House",
        "role": "doctor",
        "specialization": "General Physician",
        "gender": "Male",
        "age": "47",
        "rating": 4.9,
        "about": "Diagnostics specialist. Focuses on complex, hard-to-solve medical puzzles.",
        "image_url": "https://i.pravatar.cc/300?img=51",
        "phone": "+1-555-0209",
    },
]


def upsert_user(db, data: dict, password: str) -> User:
    existing = db.query(User).filter(User.email == data["email"]).first()
    if existing:
        for key, value in data.items():
            setattr(existing, key, value)
        existing.password_hash = hash_password(password)
        db.commit()
        db.refresh(existing)
        return existing

    user = User(
        **data,
        password_hash=hash_password(password),
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def main() -> None:
    db = SessionLocal()
    try:
        # Create patients
        patient_objs = []
        for p_data in PATIENTS:
            p = upsert_user(db, p_data, "Patient123!")
            patient_objs.append(p)
            print(f"Patient: {p.email} ({p.id})")

        # Create doctors
        doctor_objs = []
        for d_data in DOCTORS:
            d = upsert_user(db, d_data, "Doctor123!")
            doctor_objs.append(d)
            print(f"Doctor: {d.name} ({d.email})")

        # Delete all existing appointments to avoid duplicates/stale data
        db.query(Appointment).delete()
        db.commit()

        # Seed realistic appointments
        sample_apts = [
            # 1. Sara Lane
            {
                "patient": patient_objs[0],
                "doctor": doctor_objs[0],
                "offset_days": 2,
                "status": "accepted",
                "description": "Persistent throat pain and cough for the last 5 days. Hard to swallow foods.",
                "meeting_link": "https://meet.jit.si/medbridge-sara-imran"
            },
            {
                "patient": patient_objs[0],
                "doctor": doctor_objs[1],
                "offset_days": 5,
                "status": "pending",
                "description": "Occasional chest tightness during my evening runs. No other symptoms.",
                "meeting_link": None
            },
            # 2. John Doe
            {
                "patient": patient_objs[1],
                "doctor": doctor_objs[0],
                "offset_days": 1,
                "status": "accepted",
                "description": "Routine checkup and review of my blood pressure medication dosage.",
                "meeting_link": "https://meet.jit.si/medbridge-john-imran"
            },
            {
                "patient": patient_objs[1],
                "doctor": doctor_objs[1],
                "offset_days": 3,
                "status": "pending",
                "description": "Heart palpitations after caffeine consumption. Feels like skipping beats.",
                "meeting_link": None
            },
            # 3. Jane Smith
            {
                "patient": patient_objs[2],
                "doctor": doctor_objs[0],
                "offset_days": 4,
                "status": "pending",
                "description": "Chronic fatigue and lower back pain after sitting for long hours.",
                "meeting_link": None
            },
            {
                "patient": patient_objs[2],
                "doctor": doctor_objs[2],
                "offset_days": 2,
                "status": "accepted",
                "description": "Anxiety issues and panic attacks since starting my new job.",
                "meeting_link": "https://meet.jit.si/medbridge-jane-ayesha"
            },
            # 4. Alice Wonder
            {
                "patient": patient_objs[3],
                "doctor": doctor_objs[3],
                "offset_days": 3,
                "status": "accepted",
                "description": "Right knee swelling after twisting it on a trek last Saturday.",
                "meeting_link": "https://meet.jit.si/medbridge-alice-huzaira"
            },
            # 5. Bob Ross
            {
                "patient": patient_objs[4],
                "doctor": doctor_objs[4],
                "offset_days": 1,
                "status": "accepted",
                "description": "Experiencing numbness and tingling in my left hand fingers.",
                "meeting_link": "https://meet.jit.si/medbridge-bob-marcus"
            },
            # 6. Charlie Brown
            {
                "patient": patient_objs[5],
                "doctor": doctor_objs[0],
                "offset_days": 6,
                "status": "pending",
                "description": "Mild skin rash on chest and neck. No fever or pain.",
                "meeting_link": None
            },
            # 7. David Miller
            {
                "patient": patient_objs[6],
                "doctor": doctor_objs[5],
                "offset_days": 2,
                "status": "accepted",
                "description": "Dry skin patch on elbow that is itching intensely at night.",
                "meeting_link": "https://meet.jit.si/medbridge-david-ayesha-noor"
            },
            # 8. Emily Davis
            {
                "patient": patient_objs[7],
                "doctor": doctor_objs[6],
                "offset_days": 4,
                "status": "pending",
                "description": "Pre-screening for cardiovascular health assessment and family history.",
                "meeting_link": None
            },
            # 9. Frank Jones
            {
                "patient": patient_objs[8],
                "doctor": doctor_objs[9],
                "offset_days": 7,
                "status": "pending",
                "description": "Unexplained weight loss and joint pain for two months.",
                "meeting_link": None
            },
            # 10. Grace Kelly
            {
                "patient": patient_objs[9],
                "doctor": doctor_objs[8],
                "offset_days": 2,
                "status": "accepted",
                "description": "Frequent migraine headaches and visual aura. Seeking specialist advice.",
                "meeting_link": "https://meet.jit.si/medbridge-grace-elizabeth"
            }
        ]

        for s_apt in sample_apts:
            apt = Appointment(
                patient_id=s_apt["patient"].id,
                doctor_id=s_apt["doctor"].id,
                date_time=datetime.now(timezone.utc) + timedelta(days=s_apt["offset_days"]),
                status=s_apt["status"],
                description=s_apt["description"],
                meeting_link=s_apt["meeting_link"]
            )
            db.add(apt)
            db.commit()
            print(f"Seeded appointment: {apt.id} ({s_apt['status']}) between {s_apt['patient'].name} and {s_apt['doctor'].name}")

        print("\nSeed complete.")
    finally:
        db.close()


if __name__ == "__main__":
    main()
