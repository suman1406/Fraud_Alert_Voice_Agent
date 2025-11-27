"""Database viewer for fraud cases - use this to check the status of fraud cases"""
import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

import database
import json

def view_all_cases():
    """Display all fraud cases in the database"""
    cases = database.get_all_fraud_cases()
    
    print("\n" + "="*80)
    print("FRAUD ALERT DATABASE - ALL CASES")
    print("="*80 + "\n")
    
    for case in cases:
        print(f"Case ID: {case['id']}")
        print(f"Customer: {case['userName']}")
        print(f"Security ID: {case['securityIdentifier']}")
        print(f"Card Ending: {case['cardEnding']}")
        print(f"Transaction: ${case['transactionAmount']:.2f} at {case['transactionName']}")
        print(f"Location: {case['transactionLocation']}")
        print(f"Time: {case['transactionTime']}")
        print(f"Source: {case['transactionSource']}")
        print(f"Status: {case['status']}")
        print(f"Security Question: {case['securityQuestion']}")
        print(f"Security Answer: {case['securityAnswer']}")
        if case['outcomeNote']:
            print(f"Outcome: {case['outcomeNote']}")
        print("-" * 80)
    
    print(f"\nTotal cases: {len(cases)}\n")

if __name__ == "__main__":
    view_all_cases()
