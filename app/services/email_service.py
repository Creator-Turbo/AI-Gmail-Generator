from app.core.llm import get_llm
from app.core.prompts import email_prompt

def generate_email(subject: str):
    llm = get_llm()

    chain = email_prompt | llm

    response = chain.invoke({
        "subject": subject
    })

    return response.content.strip()