from dataclasses import dataclass
from datetime import datetime


@dataclass
class EnterpriseInteractionObject:
    timestamp: datetime
    channel: str
    direction: str

    source: str
    destination: str

    status: str

    call_duration: int
    talk_duration: int
    wait_duration: int

    interaction_type: str