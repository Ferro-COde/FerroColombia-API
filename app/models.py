from sqlalchemy import Column, Integer, String, DateTime, Boolean, Float, ForeignKey, JSON
from sqlalchemy.orm import relationship
from .database import Base

class GameSession(Base):
    __tablename__ = "game_sessions"

    id = Column(Integer, primary_key=True, index=True)
    player_id = Column(String, index=True)
    
    # Tiempo sesión
    session_start = Column(DateTime)
    session_end = Column(DateTime)
    
    total_score = Column(Integer)
    
    # Total estrellas (aplanado de la lista)
    total_stars_1 = Column(Integer, default=0)
    total_stars_2 = Column(Integer, default=0)
    total_stars_3 = Column(Integer, default=0)
    total_stars_4 = Column(Integer, default=0)

    levels = relationship("LevelAttempt", back_populates="session")

class LevelAttempt(Base):
    __tablename__ = "level_attempts"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("game_sessions.id"))
    
    level_number = Column(Integer)
    score = Column(Integer)
    
    completion_time = Column(Float)
    completion_date = Column(DateTime, nullable=True)
    level_start = Column(DateTime, nullable=True)
    level_end = Column(DateTime, nullable=True)
    
    # Estrellas (Booleanos)
    star_1 = Column(Boolean, default=False)
    star_2 = Column(Boolean, default=False)
    star_3 = Column(Boolean, default=False)
    star_4 = Column(Boolean, default=False)

    session = relationship("GameSession", back_populates="levels")

class LevelLog(Base):
    __tablename__ = "level_logs"

    id = Column(Integer, primary_key=True, index=True)
    player_id = Column(String, index=True)
    session_id = Column(String) # ID único de la sesión de Unity (Guid)
    
    level_number = Column(Integer)
    status = Column(String) # "Victoria", "Derrota", "Abandono"
    cause_of_failure = Column(String, nullable=True) # "Descarrilamiento", "Bancarrota", etc.
    
    score = Column(Integer) # Puntaje obtenido (incluso si perdió)
    duration_seconds = Column(Float) # Tiempo jugado en este intento
    budget_used = Column(Float) # Dinero gastado
    train_travel_time = Column(Float) # Tiempo específico del tren moviéndose
    
    # Mapa de calor: Guardaremos una lista de coordenadas [(x,y), (x,y)] como JSON
    click_data = Column(JSON, nullable=True) 
    
    timestamp = Column(DateTime)
