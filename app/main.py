from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from . import models, schemas, database

# Crear tablas en la base de datos
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="API Juego", description="API para recolección de datos de sesiones de juego")

# Dependencia para obtener la sesión de BD
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/reportes/", status_code=status.HTTP_201_CREATED)
def create_report(report: schemas.GameSessionPayload, db: Session = Depends(get_db)):
    # Helper to safely get list item or default
    def get_star_safe(lst, idx, default):
        return lst[idx] if idx < len(lst) else default

    # Crear objeto GameSession
    db_session = models.GameSession(
        player_id=report.playerID,
        session_start=report.sessionStart,
        session_end=report.sessionEnd,
        total_score=report.totalScore,
        total_stars_1=get_star_safe(report.totalStars, 0, 0),
        total_stars_2=get_star_safe(report.totalStars, 1, 0),
        total_stars_3=get_star_safe(report.totalStars, 2, 0),
        total_stars_4=get_star_safe(report.totalStars, 3, 0)
    )
    
    db.add(db_session)
    db.flush() # Para obtener db_session.id

    # Crear objetos LevelAttempt
    for level in report.levelsCompleted:
        db_level = models.LevelAttempt(
            session_id=db_session.id,
            level_number=level.levelNumber,
            score=level.score,
            completion_time=level.completionTime,
            completion_date=level.completionDate,
            level_start=level.levelStart,
            level_end=level.levelEnd,
            star_1=get_star_safe(level.estrellasCondiciones, 0, False),
            star_2=get_star_safe(level.estrellasCondiciones, 1, False),
            star_3=get_star_safe(level.estrellasCondiciones, 2, False),
            star_4=get_star_safe(level.estrellasCondiciones, 3, False)
        )
        db.add(db_level)

    # Confirmar transacción
    try:
        db.commit()
        db.refresh(db_session)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error al guardar en base de datos: {str(e)}")

    return {"status": "success", "message": "Reporte guardado correctamente", "internal_id": db_session.id}

@app.post("/analytics/log-level", status_code=status.HTTP_201_CREATED)
def log_level_attempt(log: schemas.LevelLogCreate, db: Session = Depends(get_db)):
    db_log = models.LevelLog(
        player_id=log.playerID,
        session_id=log.sessionID,
        level_number=log.levelNumber,
        status=log.status,
        cause_of_failure=log.causeOfFailure,
        score=log.score,
        duration_seconds=log.durationSeconds,
        budget_used=log.budgetUsed,
        train_travel_time=log.trainTravelTime,
        click_data=log.clickData,
        timestamp=log.timestamp
    )
    db.add(db_log)
    db.commit()
    db.refresh(db_log)
    return {"status": "logged", "id": db_log.id}

@app.get("/")
def read_root():
    return {"message": "API de Juego funcionando correctamente"}
