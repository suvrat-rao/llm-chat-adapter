from fastapi import FastAPI
from api.routes import router
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")

app = FastAPI(title="Inference API")
app.include_router(router)
