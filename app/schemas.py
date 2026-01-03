from pydantic import BaseModel, validator
from typing import List, Optional
from datetime import datetime

class LevelData(BaseModel):
    levelNumber: int
    score: int
    estrellasCondiciones: List[bool]
    completionTime: float
    completionDate: Optional[datetime] = None
    levelStart: Optional[datetime] = None
    levelEnd: Optional[datetime] = None

    @validator('completionDate', 'levelStart', 'levelEnd', pre=True)
    def parse_empty_date(cls, v):
        if isinstance(v, str) and not v.strip():
            return None
        return v

class GameSessionPayload(BaseModel):
    playerID: str
    totalScore: int
    totalStars: List[int]
    levelsCompleted: List[LevelData]
    sessionStart: datetime
    sessionEnd: datetime

    class Config:
        from_attributes = True

class LevelLogCreate(BaseModel):
    playerID: str
    sessionID: str
    levelNumber: int
    status: str
    causeOfFailure: Optional[str] = None
    score: int
    durationSeconds: float
    budgetUsed: float
    trainTravelTime: float
    clickData: Optional[List[dict]] = None # Lista de {x: 120, y: 500}
    timestamp: datetime
