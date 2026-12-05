from langgraph.graph import StateGraph, END
from workflow.state import RegistrationState
from agents.eligibility_agent import check_eligibility
from agents.capacity_agent import allocate_capacity
from agents.payment_agent import verify_payment
from agents.communication_agent import generate_message

def should_continue(state: RegistrationState):
    if state['eligibility_status'] == "ineligible":
        return "communicate"
    return "capacity"

def setup_graph():
    workflow = StateGraph(RegistrationState)
    
    workflow.add_node("eligibility", check_eligibility)
    workflow.add_node("capacity", allocate_capacity)
    workflow.add_node("payment", verify_payment)
    workflow.add_node("communication", generate_message)
    
    workflow.set_entry_point("eligibility")
    
    workflow.add_conditional_edges(
        "eligibility",
        should_continue,
        {
            "capacity": "capacity",
            "communicate": "communication"
        }
    )
    
    workflow.add_edge("capacity", "payment")
    workflow.add_edge("payment", "communication")
    workflow.add_edge("communication", END)
    
    return workflow.compile()

registration_workflow = setup_graph()
