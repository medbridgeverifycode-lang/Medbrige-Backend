"""
Script to seed the symptom trees into the database.

Run this script after running migrations to populate the symptom_trees table.

Usage:
    python seed_symptom_trees.py
"""

import sys
from sqlalchemy.orm import Session
from database.connection import SessionLocal
from models.symptom_tree import SymptomTree
from data.symptom_trees import SYMPTOM_TREES


def seed_symptom_trees():
    """Seed all symptom trees into the database."""
    db: Session = SessionLocal()

    try:
        # Check if trees already exist
        existing_count = db.query(SymptomTree).count()
        if existing_count > 0:
            print(f"Database already has {existing_count} symptom trees.")
            response = input("Do you want to replace them? (y/n): ")
            if response.lower() != 'y':
                print("Seeding cancelled.")
                return

            # Delete existing trees
            db.query(SymptomTree).delete()
            db.commit()
            print("Existing trees deleted.")

        # Insert new trees
        for condition_name, tree_data in SYMPTOM_TREES.items():
            symptom_tree = SymptomTree(
                condition_name=condition_name.lower(),
                tree_json=tree_data
            )
            db.add(symptom_tree)
            print(f"Added: {condition_name}")

        db.commit()
        print(f"\nSuccessfully seeded {len(SYMPTOM_TREES)} symptom trees!")

        # List all conditions
        print("\nAvailable conditions:")
        for name in SYMPTOM_TREES.keys():
            print(f"  - {name}")

    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")
        sys.exit(1)
    finally:
        db.close()


if __name__ == "__main__":
    seed_symptom_trees()
