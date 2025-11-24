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
def create_report(report: schemas.SessionReport, db: Session = Depends(get_db)):
    # Verificar si la sesión ya existe (opcional, pero buena práctica si id_sesion es único)
    existing_session = db.query(models.GameSession).filter(models.GameSession.session_external_id == report.id_sesion).first()
    if existing_session:
        raise HTTPException(status_code=400, detail="La sesión con este ID ya ha sido registrada.")

    # Crear objeto GameSession
    db_session = models.GameSession(
        player_id=report.id_jugador,
        session_external_id=report.id_sesion,
        start_time=report.tiempo_sesion.t_inicio,
        end_time=report.tiempo_sesion.t_final,
        total_score=report.total_puntaje,
        total_stars_destinations=report.total_estrellas.total_est_destinos,
        total_stars_time=report.total_estrellas.total_est_tiempo,
        total_stars_budget=report.total_estrellas.total_est_presupuesto,
        total_stars_life=report.total_estrellas.total__est_vida
    )
    
    # Añadir a la sesión de BD para obtener el ID generado (aunque no hacemos commit aún)
    db.add(db_session)
    db.flush() # Para obtener db_session.id

    # Crear objetos LevelAttempt
    for level in report.historial_niveles_hechos:
        db_level = models.LevelAttempt(
            session_id=db_session.id,
            level_number=level.nivel,
            start_time=level.tiempo_nivel.t_inicio,
            end_time=level.tiempo_nivel.t_final,
            attempts=level.intentos,
            score=level.puntaje,
            star_destinations=level.estrellas.est_destinos,
            star_time=level.estrellas.est_tiempo,
            star_budget=level.estrellas.est_presupuesto,
            star_life=level.estrellas.vida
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

@app.get("/")
def read_root():
    return {"message": "API de Juego funcionando correctamente"}
