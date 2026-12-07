"""Main entry point for the AI chatbot."""

import asyncio

from app.config import Config, setup_logging
from app.chatbot import Chatbot
from app.memory import ConversationMemory


async def main():
    try:
        config = Config.from_env()
    except ValueError as error:
        print(f"Configuration error: {error}")
        return

    logger = setup_logging(config.log_level)

    memory = ConversationMemory()

    memory.create_conversation(config.default_session_name)

    chatbot = Chatbot(
        groq_api_key=config.groq_api_key,
        model=config.model,
        memory=memory,
    )

    print("\n🤖 AI Chatbot Assistant")
    print(f"Model: {config.model}")
    print("Commands: /new = new chat | /quit = exit\n")

    try:
        while True:
            try:
                user_input = input("You: ").strip()

                if user_input.lower() in {"/quit", "quit", "exit"}:
                    print("Goodbye!")
                    break

                if user_input.lower() == "/new":
                    conversation = memory.create_conversation(
                        config.default_session_name
                    )
                    print(f"New conversation: {conversation.id}\n")
                    continue

                if not user_input:
                    continue

                response = await chatbot.get_response_async(user_input)
                print(f"\nBot: {response}\n")

            except KeyboardInterrupt:
                print("\nGoodbye!")
                break

            except Exception as error:
                logger.error("Chat error: %s", error)
                print(f"Sorry, something went wrong: {error}\n")

    finally:
        await chatbot.close()


if __name__ == "__main__":
    asyncio.run(main())