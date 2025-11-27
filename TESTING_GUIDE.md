# Fraud Alert Voice Agent - Testing Guide

## Overview
This fraud alert voice agent helps verify suspicious transactions for First National Bank customers.

## Database - Available Test Cases

The system has 3 pre-configured fraud cases you can test with:

### Case 1: John Smith
- **Name**: John Smith
- **Security Question**: What is the last 5 digits of your social security number?
- **Security Answer**: 12345
- **Card Ending**: 4242
- **Transaction**: $1,299.99 at Premium Electronics Store
- **Location**: Shanghai, China
- **Test Scenario**: Use for testing confirmed_safe or confirmed_fraud

### Case 2: Sarah Williams
- **Name**: Sarah Williams
- **Security Question**: What is the last 5 digits of your social security number?
- **Security Answer**: 67890
- **Card Ending**: 8888
- **Transaction**: $599.50 at Luxury Fashion Boutique
- **Location**: Paris, France
- **Test Scenario**: Use for testing confirmed_safe or confirmed_fraud

### Case 3: Michael Chen
- **Name**: Michael Chen
- **Security Question**: What is the last 5 digits of your social security number?
- **Security Answer**: 24680
- **Card Ending**: 1111
- **Transaction**: $2,499.00 at Tech Gadgets International
- **Location**: Moscow, Russia
- **Test Scenario**: Use for testing verification_failed

## Testing Scenarios

### Scenario 1: Confirmed Safe Transaction
1. Click "Connect to Fraud Department"
2. When agent asks for your name, say: "John Smith"
3. Agent will ask security question: "What is the last 5 digits of your social security number?"
4. Answer correctly: "12345"
5. Agent will describe the transaction
6. When asked if you authorized it, say: "Yes"
7. Expected outcome: Case marked as "confirmed_safe"

### Scenario 2: Confirmed Fraud
1. Click "Connect to Fraud Department"
2. When agent asks for your name, say: "Sarah Williams"
3. Agent will ask security question: "What is the last 5 digits of your social security number?"
4. Answer correctly: "67890"
5. Agent will describe the transaction
6. When asked if you authorized it, say: "No"
7. Expected outcome: Case marked as "confirmed_fraud", card blocked

### Scenario 3: Verification Failed
1. Click "Connect to Fraud Department"
2. When agent asks for your name, say: "Michael Chen"
3. Agent will ask security question: "What is the last 5 digits of your social security number?"
4. Answer INCORRECTLY: "99999" (correct answer is "24680")
5. Expected outcome: Verification fails, case cannot proceed

## Viewing Database Status

To check the database and see updated fraud cases:

```powershell
cd backend
uv run python view_database.py
```

This will show all cases with their current status and outcome notes.

## Starting the Application

Run all services:
```powershell
.\start_app.ps1
```

Or manually:
```powershell
# Terminal 1 - LiveKit Server
livekit-server --dev

# Terminal 2 - Backend Agent
cd backend
uv run python src/agent.py dev

# Terminal 3 - Frontend
cd frontend
pnpm dev
```

Then open: http://localhost:3000

## Expected Agent Behavior

The agent should:
1. Greet you professionally as First National Bank's Fraud Detection Department
2. Ask for your full name
3. Load your fraud case from the database
4. Ask a security question to verify your identity
5. If verified, explain the suspicious transaction details
6. Ask if you authorized the transaction
7. Update the database based on your response
8. Thank you and end the call

## Troubleshooting

- **Agent not responding**: Check backend logs for errors
- **Connection failed**: Ensure LiveKit server is running
- **Database errors**: Check that fraud_cases.db was created in backend/
- **Import errors**: Verify all dependencies are installed with `uv sync`
