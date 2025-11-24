from sqlalchemy import Column, Integer, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class GameSession(Base):
    __tablename__ = "game_sessions"

    id = Column(Integer, primary_key=True, index=True)
    # Datos del JSON
    player_id = Column(Integer, index=True)
    session_external_id = Column(Integer, unique=True, index=True) # id_sesion del JSON
    
    # Tiempo sesión
    start_time = Column(DateTime)
    end_time = Column(DateTime)
    
    total_score = Column(Integer)
    
    # Total estrellas (aplanado)
    total_stars_destinations = Column(Integer)
    total_stars_time = Column(Integer)
    total_stars_budget = Column(Integer)
    total_stars_life = Column(Integer)

    levels = relationship("LevelAttempt", back_populates="session")

class LevelAttempt(Base):
    __tablename__ = "level_attempts"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("game_sessions.id"))
    
    level_number = Column(Integer)
    
    # Tiempo nivel
    start_time = Column(DateTime)
    end_time = Column(DateTime)
    
    attempts = Column(Integer)
    score = Column(Integer)
    
    # Estrellas (Booleanos en el JSON para niveles)
    star_destinations = Column(Boolean)
    star_time = Column(Boolean)
    star_budget = Column(Boolean)
    star_life = Column(Boolean)

    session = relationship("GameSession", back_populates="levels")
