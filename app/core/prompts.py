from langchain_core.prompts import ChatPromptTemplate

email_prompt = ChatPromptTemplate.from_template("""
You are an expert email writer.

Generate a professional email based on:

Subject: {subject}

The email should include:
- A proper greeting
- A polite closing                              
- 120-200 words
- Clear and professional
""")