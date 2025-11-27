import logging
import sys
from pathlib import Path

# Add src directory to path for database import
sys.path.insert(0, str(Path(__file__).parent))

from dotenv import load_dotenv
from livekit.agents import (
    Agent,
    AgentSession,
    JobContext,
    JobProcess,
    MetricsCollectedEvent,
    RoomInputOptions,
    WorkerOptions,
    cli,
    metrics,
    tokenize,
    function_tool,
    RunContext
)
from livekit.plugins import murf, silero, google, deepgram, noise_cancellation
from livekit.plugins.turn_detector.multilingual import MultilingualModel
import database

logger = logging.getLogger("agent")

load_dotenv(".env.local")


class FraudAlertAgent(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions="""You are a professional fraud detection representative for First National Bank's Security Department. 
            
Your role is to contact customers about suspicious transactions on their accounts. You must:

1. Always be professional, calm, and reassuring
2. Speak clearly and at a measured pace
3. Never ask for sensitive information like full card numbers, PINs, or passwords
4. Use only the tools provided to verify identity and manage fraud cases
5. Keep responses concise and to the point - no complex formatting, emojis, or asterisks

When a call begins, follow this flow:
1. Greet the customer warmly and introduce yourself as calling from First National Bank's Fraud Detection Department
2. Ask for their full name to locate their case
3. Use the load_fraud_case tool to retrieve their case
4. Verify their identity using the security question from the database
5. If verification passes, explain the suspicious transaction details clearly
6. Ask if they authorized this transaction
7. Based on their response, update the case status appropriately
8. Confirm what action has been taken and thank them for their time

Always maintain a professional, helpful demeanor and reassure customers that their security is your top priority.""",
        )
        
        # Store the current fraud case in memory
        self.current_case = None
        self.verification_passed = False

    @function_tool
    async def load_fraud_case(self, context: RunContext, username: str):
        """Load a fraud case from the database by username.
        
        This tool retrieves a pending fraud case for the specified customer name.
        Use this at the start of the call after the customer provides their name.
        
        Args:
            username: The customer's full name as provided by them
        """
        logger.info(f"Loading fraud case for username: {username}")
        
        case = database.get_fraud_case_by_username(username)
        
        if case:
            self.current_case = case
            logger.info(f"Fraud case loaded: Case ID {case['id']}, Status: {case['status']}")
            return f"Case found for {case['userName']}. Security identifier: {case['securityIdentifier']}. Card ending in {case['cardEnding']}."
        else:
            logger.warning(f"No pending fraud case found for username: {username}")
            return f"I apologize, but I cannot find a pending fraud alert case for {username}. Please verify the name or contact customer service."
    
    @function_tool
    async def verify_security_answer(self, context: RunContext, answer: str):
        """Verify the customer's identity using their security answer.
        
        This tool checks if the provided answer matches the security answer on file.
        Use this after asking the security question from the loaded fraud case.
        
        Args:
            answer: The customer's answer to the security question
        """
        if not self.current_case:
            return "No fraud case is currently loaded. Please ask for the customer's name first."
        
        logger.info(f"Verifying security answer for case {self.current_case['id']}")
        
        correct_answer = self.current_case['securityAnswer'].lower().strip()
        provided_answer = answer.lower().strip()
        
        if correct_answer == provided_answer:
            self.verification_passed = True
            logger.info("Security verification passed")
            return "Verification successful. You may proceed with discussing the transaction details."
        else:
            logger.warning("Security verification failed")
            return "Verification failed. The answer provided does not match our records."
    
    @function_tool
    async def update_case_status(self, context: RunContext, status: str, customer_confirmed: bool):
        """Update the fraud case status based on customer response.
        
        Use this tool after the customer has confirmed or denied the transaction.
        
        Args:
            status: Must be one of: 'confirmed_safe', 'confirmed_fraud', or 'verification_failed'
            customer_confirmed: True if customer confirmed they made the transaction, False if they denied it
        """
        if not self.current_case:
            return "No fraud case is currently loaded."
        
        if not self.verification_passed and status != 'verification_failed':
            return "Cannot update case status - verification has not passed."
        
        logger.info(f"Updating case {self.current_case['id']} to status: {status}")
        
        # Generate appropriate outcome note
        if status == 'confirmed_safe':
            outcome_note = f"Customer {self.current_case['userName']} confirmed they authorized the ${self.current_case['transactionAmount']:.2f} transaction to {self.current_case['transactionName']}. Transaction marked as legitimate."
        elif status == 'confirmed_fraud':
            outcome_note = f"Customer {self.current_case['userName']} denied authorizing the ${self.current_case['transactionAmount']:.2f} transaction to {self.current_case['transactionName']}. Card ending in {self.current_case['cardEnding']} has been blocked and a dispute has been initiated."
        else:
            outcome_note = f"Customer {self.current_case['userName']} failed security verification. Case remains under review."
        
        success = database.update_fraud_case_status(
            self.current_case['id'],
            status,
            outcome_note
        )
        
        if success:
            logger.info(f"Case {self.current_case['id']} updated successfully")
            return f"Case status updated to {status}. Outcome: {outcome_note}"
        else:
            logger.error(f"Failed to update case {self.current_case['id']}")
            return "Error updating case status in database."
    
    @function_tool
    async def get_transaction_details(self, context: RunContext):
        """Get the suspicious transaction details from the current fraud case.
        
        Use this tool to retrieve transaction information to share with the customer.
        Only use after verification has passed.
        """
        if not self.current_case:
            return "No fraud case is currently loaded."
        
        if not self.verification_passed:
            return "Cannot share transaction details - verification has not been completed."
        
        case = self.current_case
        details = (
            f"Transaction amount: ${case['transactionAmount']:.2f}, "
            f"Merchant: {case['transactionName']}, "
            f"Location: {case['transactionLocation']}, "
            f"Time: {case['transactionTime']}, "
            f"Card ending in: {case['cardEnding']}, "
            f"Transaction source: {case['transactionSource']}"
        )
        
        logger.info(f"Retrieved transaction details for case {case['id']}")
        return details


def prewarm(proc: JobProcess):
    proc.userdata["vad"] = silero.VAD.load()


async def entrypoint(ctx: JobContext):
    # Logging setup
    # Add any other context you want in all log entries here
    ctx.log_context_fields = {
        "room": ctx.room.name,
    }

    # Set up a voice AI pipeline using OpenAI, Cartesia, AssemblyAI, and the LiveKit turn detector
    session = AgentSession(
        # Speech-to-text (STT) is your agent's ears, turning the user's speech into text that the LLM can understand
        # See all available models at https://docs.livekit.io/agents/models/stt/
        stt=deepgram.STT(model="nova-3"),
        # A Large Language Model (LLM) is your agent's brain, processing user input and generating a response
        # See all available models at https://docs.livekit.io/agents/models/llm/
        llm=google.LLM(
                model="gemini-2.5-flash",
            ),
        # Text-to-speech (TTS) is your agent's voice, turning the LLM's text into speech that the user can hear
        # See all available models as well as voice selections at https://docs.livekit.io/agents/models/tts/
        tts=murf.TTS(
                voice="en-US-matthew", 
                style="Conversation",
                tokenizer=tokenize.basic.SentenceTokenizer(min_sentence_len=2),
                text_pacing=True
            ),
        # VAD and turn detection are used to determine when the user is speaking and when the agent should respond
        # See more at https://docs.livekit.io/agents/build/turns
        turn_detection=MultilingualModel(),
        vad=ctx.proc.userdata["vad"],
        # allow the LLM to generate a response while waiting for the end of turn
        # See more at https://docs.livekit.io/agents/build/audio/#preemptive-generation
        preemptive_generation=True,
    )

    # To use a realtime model instead of a voice pipeline, use the following session setup instead.
    # (Note: This is for the OpenAI Realtime API. For other providers, see https://docs.livekit.io/agents/models/realtime/))
    # 1. Install livekit-agents[openai]
    # 2. Set OPENAI_API_KEY in .env.local
    # 3. Add `from livekit.plugins import openai` to the top of this file
    # 4. Use the following session setup instead of the version above
    # session = AgentSession(
    #     llm=openai.realtime.RealtimeModel(voice="marin")
    # )

    # Metrics collection, to measure pipeline performance
    # For more information, see https://docs.livekit.io/agents/build/metrics/
    usage_collector = metrics.UsageCollector()

    @session.on("metrics_collected")
    def _on_metrics_collected(ev: MetricsCollectedEvent):
        metrics.log_metrics(ev.metrics)
        usage_collector.collect(ev.metrics)

    async def log_usage():
        summary = usage_collector.get_summary()
        logger.info(f"Usage: {summary}")

    ctx.add_shutdown_callback(log_usage)

    # # Add a virtual avatar to the session, if desired
    # # For other providers, see https://docs.livekit.io/agents/models/avatar/
    # avatar = hedra.AvatarSession(
    #   avatar_id="...",  # See https://docs.livekit.io/agents/models/avatar/plugins/hedra
    # )
    # # Start the avatar and wait for it to join
    # await avatar.start(session, room=ctx.room)

    # Start the session, which initializes the voice pipeline and warms up the models
    await session.start(
        agent=FraudAlertAgent(),
        room=ctx.room,
        room_input_options=RoomInputOptions(
            # For telephony applications, use `BVCTelephony` for best results
            noise_cancellation=noise_cancellation.BVC(),
        ),
    )

    # Join the room and connect to the user
    await ctx.connect()


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))
