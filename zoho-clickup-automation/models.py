from dataclasses import dataclass
from datetime import datetime
from typing import Optional, List
from config import TicketCategory, Team

@dataclass
class ZohoTicket:
    id: str
    subject: str
    description: str
    status: str
    priority: str
    created_time: datetime
    modified_time: datetime
    contact_id: str
    contact_email: Optional[str] = None
    department_id: Optional[str] = None
    
    def __hash__(self):
        return hash((self.subject.lower().strip(), self.contact_email))

@dataclass
class CategorizedTicket:
    ticket: ZohoTicket
    category: TicketCategory
    team: Team
    confidence_score: float
    matched_keywords: List[str]

@dataclass
class ClickUpTask:
    id: str
    name: str
    description: str
    list_id: str
    status: str
    url: str

@dataclass
class ProcessingResult:
    ticket_id: str
    category: TicketCategory
    team: Team
    clickup_task_id: Optional[str]
    success: bool
    error_message: Optional[str]
    timestamp: datetime