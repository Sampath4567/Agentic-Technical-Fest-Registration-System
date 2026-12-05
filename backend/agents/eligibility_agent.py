from workflow.state import RegistrationState

def check_eligibility(state: RegistrationState) -> RegistrationState:
    event = state['event']
    members = state['members']
    reasons = []

    # Check team size
    if not (event.min_team_size <= len(members) <= event.max_team_size):
        reasons.append(f"Team size must be between {event.min_team_size} and {event.max_team_size} members.")

    # Check member eligibility
    for member in members:
        if not (event.min_year <= member.year <= event.max_year):
            reasons.append(f"Member {member.name} is in year {member.year} but this event requires years {event.min_year}–{event.max_year}.")
        if member.branch not in event.allowed_branches:
            reasons.append(f"Member {member.name}'s branch {member.branch} is not allowed.")

    state['eligibility_reasons'] = reasons
    state['eligibility_status'] = "eligible" if len(reasons) == 0 else "ineligible"
    
    return state
