# LinkedIn Post Content - Day 6: Fraud Alert Voice Agent

## Main Post Text

🚨 Day 6 of the Murf AI Voice Agent Challenge: Fraud Alert Voice Agent! 🚨

Built a sophisticated AI-powered fraud detection system for First National Bank that handles suspicious transaction verification through natural voice conversations.

🎯 **Key Features Implemented:**

✅ SQLite database with multiple fraud cases for testing
✅ Intelligent security verification flow with custom questions
✅ Real-time fraud case management with 3 distinct outcomes:
   • Confirmed Safe - Customer authorizes transaction
   • Confirmed Fraud - Card blocked & dispute initiated  
   • Verification Failed - Security check unsuccessful
✅ Professional banking persona with calm, reassuring tone
✅ Complete CRUD operations for fraud case tracking
✅ Custom branded UI with bank theme

🔧 **Tech Stack:**
- LiveKit Agents for voice AI pipeline
- Google Gemini 2.5 Flash for natural language understanding
- Murf Falcon TTS for ultra-fast, natural voice synthesis
- Deepgram Nova-3 for speech-to-text
- SQLite for fraud case persistence
- Next.js + TypeScript frontend

💡 **What I Learned:**
The challenge was creating a fraud agent that balances security with user experience. The agent never asks for sensitive information (no PINs, full card numbers) while still providing robust identity verification through security questions.

The most interesting part was designing the conversation flow to handle three different verification paths seamlessly, updating the database in real-time based on customer responses.

🎤 Using **Murf Falcon TTS** - the fastest text-to-speech API available - made the agent incredibly responsive and natural-sounding, crucial for a professional banking interaction.

This is part of the **Murf AI Voice Agent Challenge** - building 10 voice agents in 10 days! 

Check out the demo video 👇

#MurfAIVoiceAgentsChallenge #10DaysofAIVoiceAgents #VoiceAI #AIAgents #LiveKit #MurfAI #FraudDetection #BankingSecurity #AIInnovation

---

## Video Recording Guidelines

**What to show in your demo video:**

1. **Introduction (5-10 seconds)**
   - Show the fraud alert UI with "Connect to Fraud Department" button
   - Briefly mention it's a fraud detection agent for First National Bank

2. **Scenario 1: Confirmed Safe (30-45 seconds)**
   - Click connect
   - Say "John Smith" when asked
   - Answer security question: "Johnson"
   - Listen to transaction details
   - Confirm: "Yes, I made that transaction"
   - Show the outcome

3. **Scenario 2: Confirmed Fraud (30-45 seconds)**
   - Reconnect
   - Say "Sarah Williams"
   - Answer security question: "Blue"
   - Listen to transaction details  
   - Deny: "No, I did not make that transaction"
   - Show the fraud alert and card blocking message

4. **Show Database (10-15 seconds)**
   - Run: `uv run python view_database.py`
   - Show the updated case statuses in the database
   - Highlight the outcome notes showing safe/fraud results

**Total Video Length:** 1.5 - 2 minutes

**Tips:**
- Use screen recording software (OBS, Loom, or Windows Game Bar)
- Ensure audio is clear so viewers can hear the agent
- Add captions if possible for accessibility
- Keep it engaging - show the real-time interaction

---

## Hashtags to Include

Required:
- #MurfAIVoiceAgentsChallenge
- #10DaysofAIVoiceAgents

Recommended additional:
- #VoiceAI
- #AIAgents
- #LiveKit
- #MurfAI
- #FraudDetection
- #BankingSecurity
- #ConversationalAI
- #AIInnovation
- #TechChallenge
- #BuildInPublic

---

## Tags to Include

When posting, make sure to tag:
- **@Murf AI** (official Murf AI LinkedIn page)
- Any team members or collaborators
- **@LiveKit** (if mentioning the framework)

---

## Alternative Shorter Post (if character limit is an issue)

🚨 Built a Fraud Alert Voice Agent for Day 6 of the Murf AI Voice Agent Challenge!

The AI agent handles suspicious transaction verification for a fictional bank with:
• Smart security verification
• 3 verification outcomes (safe/fraud/failed)
• SQLite database for case management
• Professional banking persona

Powered by Murf Falcon TTS, Google Gemini, LiveKit Agents, and Deepgram.

Demo video below! 👇

#MurfAIVoiceAgentsChallenge #10DaysofAIVoiceAgents #VoiceAI #AIAgents
