"""
Create all database tables. Run once before seeding.

    python init_db.py
"""
from database.connection import Base, engine

# Import all models so metadata is registered
from models.user import User  # noqa: F401
from models.appointment import Appointment  # noqa: F401
from models.consultation import Consultation  # noqa: F401
from models.report import Report  # noqa: F401
from models.symptom_tree import SymptomTree  # noqa: F401
from models.ai_result import AIResult  # noqa: F401
from models.chief_complaint import ChiefComplaint  # noqa: F401
from models.medication import Medication  # noqa: F401
from models.reminder import Reminder  # noqa: F401


def main() -> None:
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully.")


if __name__ == "__main__":
    main()
