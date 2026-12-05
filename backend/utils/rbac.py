from fastapi import Header, HTTPException

def verify_admin(x_role: str = Header(None)):
    if x_role != "admin":
        raise HTTPException(status_code=403, detail="Forbidden. Admin access required.")
    return x_role

def verify_participant(x_role: str = Header(None)):
    if x_role not in ["participant", "admin"]:
        raise HTTPException(status_code=403, detail="Forbidden. Participant access required.")
    return x_role
