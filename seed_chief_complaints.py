"""
Seed script for chief complaint categories.
Run this after migrating the database to populate chief complaints table.
"""
import sys
from sqlalchemy.orm import Session

from database.connection import SessionLocal
from models.chief_complaint import ChiefComplaint
from data.chief_complaints import CHIEF_COMPLAINTS


def seed_chief_complaints(db: Session):
    """Seed the database with chief complaint categories."""
    print("Starting chief complaints seeding...")

    # Check if data already exists
    existing = db.query(ChiefComplaint).count()
    if existing > 0:
        print(f"Chief complaints already seeded ({existing} records found). Skipping...")
        return

    # Insert each chief complaint
    for category_name, data in CHIEF_COMPLAINTS.items():
        chief_complaint = ChiefComplaint(
            category_name=data["category_name"],
            display_name=data["display_name"],
            description=data.get("description"),
            recommended_specialist=data["recommended_specialist"],
            connected_symptoms=data["connected_symptoms"],
            mapped_conditions=data["mapped_conditions"]
        )
        db.add(chief_complaint)
        print(f"  Added: {data['display_name']} -> {data['recommended_specialist']}")

    db.commit()
    print(f"[OK] Successfully seeded {len(CHIEF_COMPLAINTS)} chief complaint categories")


def main():
    """Main function to run seeding."""
    db = SessionLocal()
    try:
        seed_chief_complaints(db)
    except Exception as e:
        print(f"[ERROR] Error seeding chief complaints: {str(e)}")
        db.rollback()
        sys.exit(1)
    finally:
        db.close()


if __name__ == "__main__":
    main()
