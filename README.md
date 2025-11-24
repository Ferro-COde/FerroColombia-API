# API Juego

API para recolección de datos de sesiones de juego FerroColombia (proyecto de grado), construida con FastAPI y SQLAlchemy.

## Descripción

Esta API permite registrar reportes de sesiones de juego, incluyendo información del jugador, puntajes, tiempos, y detalles por nivel.

## Requisitos

* Python 3.8+
* Dependencias listadas en `requirements.txt`:
    * fastapi
    * uvicorn
    * sqlalchemy
    * pydantic

## Instalación

1.  **Clonar el repositorio** (si aplica) o navegar a la carpeta del proyecto.

2.  **Crear un entorno virtual**:
    ```bash
    python -m venv .venv
    ```

3.  **Activar el entorno virtual**:
    *   En Windows:
        ```bash
        .venv\Scripts\activate
        ```
    *   En macOS/Linux:
        ```bash
        source .venv/bin/activate
        ```

4.  **Instalar las dependencias**:
    ```bash
    pip install -r requirements.txt
    ```

## Ejecución

Para iniciar el servidor de desarrollo, ejecuta el siguiente comando desde la raíz del proyecto:

```bash
uvicorn app.main:app --reload
```

La API estará disponible en `http://127.0.0.1:8000`.

## Documentación Interactiva

FastAPI genera documentación automática. Una vez que el servidor esté corriendo, puedes acceder a:

*   **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
*   **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## Endpoints Principales

### `GET /`

Verifica que la API esté funcionando.

**Respuesta:**
```json
{
  "message": "API de Juego funcionando correctamente"
}
```

### `POST /reportes/`

Registra un nuevo reporte de sesión de juego.

**Body (JSON):**

```json
{
    "id_jugador": 45,
    "id_sesion": 56, 
    "tiempo_sesion": {
        "t_inicio": "2025-10-26 14:35:10.543",
        "t_final": "2025-10-26 15:05:59.56"
    },
    "total_puntaje": 731982,
    "total_estrellas": {
        "total_est_destinos": 8,
        "total_est_tiempo": 5,
        "total_est_presupuesto": 1,
        "total__est_vida": 3
    },
    "historial_niveles_hechos": [
        {
            "nivel": 1,
            "tiempo_nivel": {
                "t_inicio": "2025-10-26 14:35:10.543",
                "t_final": "2025-10-26 15:05:59.56"
            },
            "intentos": 2,
            "puntaje": 731982,
            "estrellas": {
                "est_destinos": true,
                "est_tiempo": true,
                "est_presupuesto": false,
                "vida": false
            }
        }
    ]
}
```
