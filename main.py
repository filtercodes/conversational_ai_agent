import os
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface
from elevenlabs.types import ConversationConfig

def main():
    """
    Main function to set up and run the Eleven Labs conversational agent.
    """
    # Load environment variables from a .env file
    load_dotenv()
    api_key = os.getenv("ELEVENLABS_API_KEY")
    agent_id = os.getenv("ELEVENLABS_AGENT_ID")

    if not api_key or not agent_id:
        print("Error: Make sure to set ELEVENLABS_API_KEY and ELEVENLABS_AGENT_ID in your .env file.")
        return

    # --- Configuration ---
    user_name = "User"
    schedule = "9 AM - Team Meeting, 11 AM - Project Work, 1 PM - Lunch Break, 3 PM - Client Call, 5 PM - Wrap Up"
    prompt = f"You are a helpful assistant. Your interlocutor has the following schedule: {schedule}."
    first_message = f"Hello {user_name}, how can I help you today?"

    # --- Conversation Setup ---
    conversation_override = {
        "agent": {
            "prompt": {
                "prompt": prompt,
            },
            "first_message": first_message,
        },
    }

    config = ConversationConfig(
        conversation_config_override=conversation_override,
    )

    client = ElevenLabs(api_key=api_key)

    # --- Callback Functions ---
    def print_agent_response(response):
        print(f"Agent: {response}")

    def print_interrupted_response(original, corrected):
        print(f"Agent interrupted, truncated response: {corrected}")

    def print_user_transcript(transcript):
        print(f"User: {transcript}")

    # --- Initialize and Start Conversation ---
    conversation = Conversation(
        client,
        agent_id,
        config=config,
        requires_auth=True,
        audio_interface=DefaultAudioInterface(),
        callback_agent_response=print_agent_response,
        callback_agent_response_correction=print_interrupted_response,
        callback_user_transcript=print_user_transcript,
    )

    print("Starting conversation... (Press Ctrl+C to exit)")
    conversation.start_session()

if __name__ == "__main__":
    main()
