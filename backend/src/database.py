import sqlite3
import json
import logging
from typing import Optional, Dict, Any
from pathlib import Path

logger = logging.getLogger("database")

DB_PATH = Path(__file__).parent.parent / "fraud_cases.db"


def init_database():
    """Initialize the fraud cases database with schema and sample data."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create table if not exists
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS fraud_cases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            userName TEXT NOT NULL,
            securityIdentifier TEXT NOT NULL,
            securityQuestion TEXT NOT NULL,
            securityAnswer TEXT NOT NULL,
            cardEnding TEXT NOT NULL,
            transactionAmount REAL NOT NULL,
            transactionName TEXT NOT NULL,
            transactionTime TEXT NOT NULL,
            transactionCategory TEXT NOT NULL,
            transactionSource TEXT NOT NULL,
            transactionLocation TEXT NOT NULL,
            status TEXT NOT NULL,
            outcomeNote TEXT
        )
    """)
    
    # Check if we need to add sample data
    cursor.execute("SELECT COUNT(*) FROM fraud_cases")
    if cursor.fetchone()[0] == 0:
        # Insert sample fraud cases
        sample_cases = [
            {
                "userName": "John Smith",
                "securityIdentifier": "12345",
                "securityQuestion": "What is the last 5 digits of your social security number?",
                "securityAnswer": "12345",
                "cardEnding": "4242",
                "transactionAmount": 1299.99,
                "transactionName": "Premium Electronics Store",
                "transactionTime": "2025-01-27 14:30:00",
                "transactionCategory": "e-commerce",
                "transactionSource": "alibaba.com",
                "transactionLocation": "Shanghai, China",
                "status": "pending_review",
                "outcomeNote": None
            },
            {
                "userName": "Sarah Williams",
                "securityIdentifier": "67890",
                "securityQuestion": "What is the last 5 digits of your social security number?",
                "securityAnswer": "67890",
                "cardEnding": "8888",
                "transactionAmount": 599.50,
                "transactionName": "Luxury Fashion Boutique",
                "transactionTime": "2025-01-27 09:15:00",
                "transactionCategory": "retail",
                "transactionSource": "fashionworld.fr",
                "transactionLocation": "Paris, France",
                "status": "pending_review",
                "outcomeNote": None
            },
            {
                "userName": "Michael Chen",
                "securityIdentifier": "24680",
                "securityQuestion": "What is the last 5 digits of your social security number?",
                "securityAnswer": "24680",
                "cardEnding": "1111",
                "transactionAmount": 2499.00,
                "transactionName": "Tech Gadgets International",
                "transactionTime": "2025-01-27 18:45:00",
                "transactionCategory": "electronics",
                "transactionSource": "techbuy.ru",
                "transactionLocation": "Moscow, Russia",
                "status": "pending_review",
                "outcomeNote": None
            }
        ]
        
        for case in sample_cases:
            cursor.execute("""
                INSERT INTO fraud_cases (
                    userName, securityIdentifier, securityQuestion, securityAnswer,
                    cardEnding, transactionAmount, transactionName, transactionTime,
                    transactionCategory, transactionSource, transactionLocation,
                    status, outcomeNote
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                case["userName"], case["securityIdentifier"], case["securityQuestion"],
                case["securityAnswer"], case["cardEnding"], case["transactionAmount"],
                case["transactionName"], case["transactionTime"], case["transactionCategory"],
                case["transactionSource"], case["transactionLocation"],
                case["status"], case["outcomeNote"]
            ))
        
        logger.info(f"Initialized database with {len(sample_cases)} sample fraud cases")
    
    conn.commit()
    conn.close()


def get_fraud_case_by_username(username: str) -> Optional[Dict[str, Any]]:
    """Retrieve a fraud case by username."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT * FROM fraud_cases 
        WHERE LOWER(userName) = LOWER(?) AND status = 'pending_review'
        LIMIT 1
    """, (username,))
    
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return dict(row)
    return None


def update_fraud_case_status(case_id: int, status: str, outcome_note: str) -> bool:
    """Update the status and outcome of a fraud case."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        UPDATE fraud_cases 
        SET status = ?, outcomeNote = ?
        WHERE id = ?
    """, (status, outcome_note, case_id))
    
    success = cursor.rowcount > 0
    conn.commit()
    conn.close()
    
    if success:
        logger.info(f"Updated fraud case {case_id} to status: {status}")
    
    return success


def get_all_fraud_cases() -> list:
    """Retrieve all fraud cases (for debugging purposes)."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM fraud_cases")
    rows = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in rows]


# Initialize database on module import
init_database()
