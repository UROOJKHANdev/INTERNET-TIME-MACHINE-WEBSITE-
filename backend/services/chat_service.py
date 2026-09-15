from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import uuid4

from model.inference import generate_response
from system_prompt import build_system_prompt

@dataclass
class Conversation:
    conversation_id: str
    messages: list[dict[str, str]] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

conversations: dict[str, Conversation] = {}

def create_conversation() -> Conversation:
    conversation = Conversation(conversation_id=str(uuid4()))
    conversations[conversation.conversation_id] = conversation
    return conversation

def get_conversation(conversation_id: str) -> Conversation | None:
    return conversations.get(conversation_id)

def reset_conversation(conversation_id: str) -> Conversation:
    conversation = conversations[conversation_id]
    conversation.messages.clear()
    return conversation

def delete_conversation(conversation_id: str) -> bool:
    return conversations.pop(conversation_id, None) is not None

def chat(conversation: Conversation, message: str, selected_year: int, selected_category: str | None) -> str:
    conversation.messages.append({"role": "user", "content": message})
    transcript = "\n".join(f"{item['role'].title()}: {item['content']}" for item in conversation.messages[-8:])
    prompt = f"{build_system_prompt(selected_year, selected_category)}\n\nConversation:\n{transcript}\n\nGuide:"
    response = generate_response(prompt)
    conversation.messages.append({"role": "assistant", "content": response})
    return response
