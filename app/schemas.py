from pydantic import BaseModel
from typing import List
from datetime import datetime

# Sub-modelos para estructuras anidadas

class TimeRange(BaseModel):
    t_inicio: datetime
    t_final: datetime

class StarsTotal(BaseModel):
    total_est_destinos: int
    total_est_tiempo: int
    total_est_presupuesto: int
    total__est_vida: int  # Nota: el JSON original tiene doble guion bajo, lo mantenemos para coincidir

class StarsLevel(BaseModel):
    est_destinos: bool
    est_tiempo: bool
    est_presupuesto: bool
    vida: bool

class LevelReport(BaseModel):
    nivel: int
    tiempo_nivel: TimeRange
    intentos: int
    puntaje: int
    estrellas: StarsLevel

class SessionReport(BaseModel):
    id_jugador: int
    id_sesion: int
    tiempo_sesion: TimeRange
    total_puntaje: int
    total_estrellas: StarsTotal
    historial_niveles_hechos: List[LevelReport]

    class Config:
        orm_mode = True
