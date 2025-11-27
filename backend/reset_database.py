"""Reset database script - deletes the existing database and reinitializes it"""
import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

# Delete existing database
db_path = Path(__file__).parent / "fraud_cases.db"
if db_path.exists():
    db_path.unlink()
    print(f"Deleted existing database: {db_path}")

# Reinitialize database
import database
print("\nDatabase reinitialized with updated security questions!")
print("\nRunning view_database to show new cases...\n")

# Show the new cases
import view_database
view_database.view_all_cases()
