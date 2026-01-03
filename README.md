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
    "playerID": "b4c8351b-f2ab-48e4-b826-a4a258d12f7c",
    "totalScore": 9717,
    "totalStars": [3, 3, 3, 3],
    "levelsCompleted": [
        {
            "levelNumber": 1,
            "score": 2984,
            "estrellasCondiciones": [true, true, true, true],
            "completionTime": 49.257,
            "completionDate": "2026-01-02 00:24:32.318",
            "levelStart": "2026-01-02 22:50:53.854",
            "levelEnd": "2026-01-02 00:24:32.318"
        },
        {
            "levelNumber": 2,
            "score": 2955,
            "estrellasCondiciones": [true, true, true, true],
            "completionTime": 90.518,
            "completionDate": "2026-01-02 00:47:44.940",
            "levelStart": "2026-01-02 00:45:19.142",
            "levelEnd": "2026-01-02 00:47:44.940"
        }
    ],
    "sessionStart": "2026-01-02 23:06:26.642",
    "sessionEnd": "2026-01-02 23:08:27.705"
}
```
