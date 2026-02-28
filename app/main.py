# from fastapi import FastAPI
# from app.api.routes import router

# app = FastAPI(
#     title="SmartMail AI",
#     description="Agentic Email Generator using FastAPI + LangChain + Gemini",
#     version="1.0.0"
# )

# app.include_router(router)

# @app.get("/health")
# def health():
#     return {"status": "ok"}
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router

app = FastAPI(
    title="SmartMail AI",
    description="Agentic Email Generator using FastAPI + LangChain + Gemini",
    version="1.0.0"
)

# Enable CORS (VERY IMPORTANT for frontend connection)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # You can restrict later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

@app.get("/health")
def health():
    return {"status": "ok"}