from fastapi import FastAPI
from pydantic import BaseModel

from core.engine import ChronoDBEngine


app = FastAPI(
    title="ChronoDB",
    version="1.0.0"
)

db = ChronoDBEngine()


class InsertRequest(BaseModel):

    entity: str
    variable: str
    time: float
    value: float


@app.get("/")

def home():

    return {
        "message": "ChronoDB Functional Calculus Engine"
    }


@app.post("/insert")

def insert(data: InsertRequest):

    return db.insert(
        entity=data.entity,
        variable=data.variable,
        time=data.time,
        value=data.value
    )


@app.get("/query")

def query(
    entity: str,
    variable: str,
    start: float,
    end: float
):

    return db.query(
        entity,
        variable,
        start,
        end
    )


@app.get("/state")

def state(
    entity: str,
    variable: str,
    time: float
):

    return db.state_at(
        entity,
        variable,
        time
    )