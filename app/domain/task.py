from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class User:
    id: str = None
    name: str = ''
    document: str = ''
    status: str = 'PENDING'
    created_at: Optional[datetime] = None
