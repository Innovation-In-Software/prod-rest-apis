from fastapi import FastAPI, Request
import logging
import inspect

app = FastAPI()

logging.basicConfig(level=logging.CRITICAL)
logger = logging.getLogger(__name__)


@app.middleware("http") # decorator
async def log_requests(request: Request, call_next):
    logger.info(f"{request.method} {request.url.path}")  # DRY
    logger.error(inspect.currentframe().f_code.co_name)
    response = await call_next(request)
    return response

@app.get("/")
def hello():
    return {"message": "Hello"}

@app.get("/answer")
def theanswer():
    return {"message": "42"}

@app.get("/football")
def bestfootballteam():
    return {"message": "Cowboys"}