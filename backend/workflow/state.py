from typing import TypedDict, List, Optional
from models import Event, Member

class RegistrationState(TypedDict):
    registration_id: str
    event: Event
    team_name: str
    members: List[Member]
    
    eligibility_status: str
    eligibility_reasons: List[str]
    
    slot_status: str
    waitlist_position: Optional[int]
    
    payment_confirmed: bool
    payment_transaction_id: Optional[str]
    payment_amount: float
    payment_verified: bool
    payment_issues: List[str]
    
    messages: List[dict]
