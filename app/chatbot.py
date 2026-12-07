"""Groq-powered asynchronous chatbot."""

import logging

from groq import AsyncGroq

from app.memory import ConversationMemory


logger = logging.getLogger(__name__)


class Chatbot:
    """AI chatbot using the official Groq SDK."""

    def __init__(
        self,
        groq_api_key: str,
        model: str,
        memory: ConversationMemory,
    ):
        self.client = AsyncGroq(api_key=groq_api_key)
        self.model = model
        self.memory = memory

    async def get_response_async(self, user_input: str) -> str:
        """Send a message to Groq and return the assistant response."""

        if not user_input.strip():
            raise ValueError("Message cannot be empty.")

        self.memory.add_message("user", user_input)

        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=self.memory.get_messages(),
                temperature=0.7,
                max_tokens=1024,
            )

            assistant_message = response.choices[0].message.content

            if not assistant_message:
                raise RuntimeError("Groq returned an empty response.")

            self.memory.add_message("assistant", assistant_message)
            self.memory.save_conversation()

            return assistant_message

        except Exception:
            logger.exception("Groq API request failed.")
            raise

    async def close(self) -> None:
        """Close the asynchronous Groq client."""

        await self.client.close()