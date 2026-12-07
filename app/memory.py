"""Conversation memory and JSON persistence."""

import json
import logging
from pathlib import Path

from app.models import Conversation, Message


logger = logging.getLogger(__name__)


class ConversationMemory:
    """Manage multiple conversation sessions."""

    def __init__(self, data_dir: Path | None = None):
        self.data_dir = data_dir or Path("data")
        self.data_dir.mkdir(parents=True, exist_ok=True)

        self.conversations: dict[str, Conversation] = {}
        self.current_conversation: Conversation | None = None

    def create_conversation(self, name: str = "chat") -> Conversation:
        """Create and activate a new conversation."""

        conversation = Conversation(name=name)

        self.conversations[conversation.id] = conversation
        self.current_conversation = conversation

        logger.info("Created conversation: %s", conversation.id)

        return conversation

    def add_message(self, role: str, content: str) -> None:
        """Add a message to the active conversation."""

        if self.current_conversation is None:
            self.create_conversation()

        message = Message(role=role, content=content)

        self.current_conversation.messages.append(message)

    def get_messages(self) -> list[dict[str, str]]:
        """Return conversation history for the Groq API."""

        if self.current_conversation is None:
            return []

        return [
            {"role": message.role, "content": message.content}
            for message in self.current_conversation.messages
        ]

    def save_conversation(self) -> Path | None:
        """Save the active conversation as JSON."""

        if self.current_conversation is None:
            return None

        file_path = self.data_dir / f"{self.current_conversation.id}.json"

        with file_path.open("w", encoding="utf-8") as file:
            json.dump(
                self.current_conversation.model_dump(mode="json"),
                file,
                indent=4,
                ensure_ascii=False,
            )

        logger.info("Saved conversation: %s", file_path)

        return file_path

    def load_conversation(self, conversation_id: str) -> Conversation:
        """Load a conversation from JSON."""

        file_path = self.data_dir / f"{conversation_id}.json"

        if not file_path.exists():
            raise FileNotFoundError(
                f"Conversation not found: {conversation_id}"
            )

        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        conversation = Conversation.model_validate(data)

        self.conversations[conversation.id] = conversation
        self.current_conversation = conversation

        return conversation