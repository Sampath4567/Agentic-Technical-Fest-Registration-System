from workflow.state import RegistrationState
from database import registrations_db

def allocate_capacity(state: RegistrationState) -> RegistrationState:
    event = state['event']
    
    confirmed_teams = 0
    waitlisted_teams = 0
    
    for reg in registrations_db.values():
        if reg.event_id == event.id:
            if reg.slot_status == "confirmed":
                confirmed_teams += 1
            elif reg.slot_status == "waitlisted":
                waitlisted_teams += 1
    
    if confirmed_teams < event.max_teams:
        state['slot_status'] = "confirmed"
        state['waitlist_position'] = None
    else:
        state['slot_status'] = "waitlisted"
        state['waitlist_position'] = waitlisted_teams + 1

    return state
