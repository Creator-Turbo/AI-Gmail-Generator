from fastapi import APIRouter, HTTPException
from app.schemas.email_schema import EmailRequest
from app.services.email_service import generate_email

router = APIRouter()

# @router.post("/generate-email")
# def create_email(request: EmailRequest):
#     try:
#         result = generate_email(request.subject, request.tone)
#         return result
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))

@router.post("/generate-email")
def create_email(request: EmailRequest):
    result = generate_email(request.subject)
    return result