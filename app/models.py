from sqlalchemy import Column, Integer, String, Text, DateTime, JSON
from sqlalchemy.sql import func
from app.database import Base


class Summary(Base):
    __tablename__ = "summaries"

    # PK
    id = Column(
        Integer, 
        primary_key=True, 
        index=True,
        autoincrement=True,
        comment="Unique identifier for each summary"
        )
    
    # Text Fields
    original_text = Column(
        Text, 
        nullable=False,
        comment="The original text that was summarized"
        )
    
    summary_title = Column(
        String(500),
        nullable=False,
        comment="LLM generated title"
        )
    
    summary_content = Column(
        Text, 
        nullable=False, 
        comment="LLM generated summary content"
        )
    
    # JSON
    key_points = Column(
        JSON, 
        nullable=False,
        comment="Array of key points from the summary"
        )
    
    # Metadata timestamps
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        comment="Timestamp when the summary was created"
        )
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
        comment="Timestamp when the summary was last updated"
        )
    
    # Indexing strategy
    __table_args__ = (
        {'comment': 'Table storing summarized texts and their metadata'},
    )

    def __repr__(self):
        return f"<Summary(id={self.id}, title={self.summary_title})>"
    