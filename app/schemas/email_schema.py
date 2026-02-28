from pydantic import BaseModel, Field

class EmailRequest(BaseModel):
    subject: str = Field(..., example="Request for project deadline extension")
    # tone: str = Field(default="professional", example="formal")

class EmailResponse(BaseModel):
    generated_email: str