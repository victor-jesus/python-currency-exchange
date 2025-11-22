from pydantic import BaseModel

class Currency(BaseModel):
    code: str
    codein: str
    name: str
    high: float
    low: float
    bid: float