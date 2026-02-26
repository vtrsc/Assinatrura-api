from fastapi import FastAPI
from endpoints import assinatura

app = FastAPI(title="Assinatura API")

app.include_router(assinatura.router)