from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class ChatMessage(Base):
    """Chat message model for storing conversation history."""
    
    __tablename__ = 'chat_messages'
    
    id: int = Column(Integer, primary_key=True, autoincrement=True)
    user_message: str = Column(Text, nullable=False)
    bot_response: str = Column(Text, nullable=False)
    timestamp: datetime = Column(DateTime, default=datetime.utcnow, nullable=False)
    session_id: str = Column(String(255), nullable=True)
    is_error: bool = Column(Boolean, default=False, nullable=False)
    
    def __repr__(self) -> str:
        """String representation of the chat message."""
        return f'<ChatMessage(id={self.id}, timestamp={self.timestamp})>'
    
    def to_dict(self) -> dict:
        """Convert model instance to dictionary."""
        return {
            'id': self.id,
            'user_message': self.user_message,
            'bot_response': self.bot_response,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None,
            'session_id': self.session_id,
            'is_error': self.is_error
        }
