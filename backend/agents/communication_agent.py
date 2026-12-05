from workflow.state import RegistrationState
from langchain_ollama import ChatOllama
from config import OLLAMA_BASE_URL, OLLAMA_MODEL

def generate_message(state: RegistrationState) -> RegistrationState:
    event = state['event']
    members = state['members']
    names = ", ".join([m.name for m in members])
    
    prompt = ""
    
    if state['eligibility_status'] == "ineligible":
        reasons = "\n".join([f"- {r}" for r in state['eligibility_reasons']])
        prompt = f"Write a polite rejection email for team '{state['team_name']}' (members: {names}) applying to event '{event.name}'. Explain they are not eligible because:\n{reasons}\nSign as 'Fest Team'."
    elif not state['payment_verified']:
        issues = "\n".join([f"- {r}" for r in state['payment_issues']])
        prompt = f"Write an email for team '{state['team_name']}' (members: {names}) applying to event '{event.name}'. Explain there is a payment issue:\n{issues}\nAsk them to retry. Sign as 'Fest Team'."
    elif state['slot_status'] == "waitlisted":
        prompt = f"Write an email for team '{state['team_name']}' (members: {names}) applying to event '{event.name}'. Explain they have been placed on the waitlist at position {state['waitlist_position']}. Sign as 'Fest Team'."
    elif state['slot_status'] == "confirmed" and state['payment_verified']:
        prompt = f"Write an enthusiastic confirmation email for team '{state['team_name']}' (members: {names}) applying to event '{event.name}'. Mention their registration is confirmed and transaction ID is {state['payment_transaction_id']}. Sign as 'Fest Team'."

    fallback_message = "Your registration status has been updated. Please check the portal for details."

    if not prompt:
        state['messages'].append({"role": "system", "content": fallback_message})
        return state

    try:
        llm = ChatOllama(model=OLLAMA_MODEL, base_url=OLLAMA_BASE_URL, temperature=0.7)
        response = llm.invoke(prompt)
        content = response.content
    except Exception as e:
        print(f"Failed to generate message with Ollama: {e}")
        # Deterministic fallback
        if state['eligibility_status'] == "ineligible":
            content = f"Registration rejected due to eligibility issues: {state['eligibility_reasons']}"
        elif not state['payment_verified']:
            content = f"Payment verification failed: {state['payment_issues']}"
        elif state['slot_status'] == "waitlisted":
            content = f"You are on the waitlist at position {state['waitlist_position']}."
        else:
            content = f"Registration confirmed! Transaction ID: {state['payment_transaction_id']}."

    state['messages'].append({"role": "system", "content": content})
    
    return state
