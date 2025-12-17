
from fastapi import APIRouter, Header, Depends, HTTPException
from app.core.security import decode_token

router = APIRouter()

def admin_only(token: str = Header(...)):
    data = decode_token(token)
    if data.get("role") != "admin":
        raise HTTPException(403, "Admin only")
    return data

@router.get("/admin")
def admin_panel(payload=Depends(admin_only)):
    return {"status": "admin access"}
