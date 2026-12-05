import uuid
from workflow.state import RegistrationState

def verify_payment(state: RegistrationState) -> RegistrationState:
    event = state['event']
    issues = []
    
    if not state.get('payment_confirmed'):
        issues.append("Mock payment was not confirmed")
        state['payment_verified'] = False
        state['payment_issues'] = issues
        return state

    # Mock simulation
    state['payment_verified'] = True
    state['payment_amount'] = event.fee
    state['payment_transaction_id'] = f"TXN-{uuid.uuid4().hex[:8].upper()}"
    state['payment_issues'] = issues
    
    return state
