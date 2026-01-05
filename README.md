# API Juego - FerroColombia (Firebase Edition)

API para la recolección de datos y analítica de sesiones de juego para el proyecto "FerroColombia".
Esta versión está construida sobre una arquitectura **Serverless** utilizando **Google Cloud Functions (2nd Gen)**, **Firestore** y **Flask**.

## 🚀 Tecnologías

* **Runtime:** Python 3.12
* **Framework Web:** Flask (dentro de Cloud Functions)
* **Base de Datos:** Google Cloud Firestore (NoSQL)
* **Validación de Datos:** Pydantic
* **Infraestructura:** Firebase Cloud Functions

## 📋 Requisitos Previos

1.  **Python 3.12** instalado.
2.  **Node.js y npm** (para las herramientas de Firebase).
3.  **Firebase CLI** instalado globalmente:
    ```bash
    npm install -g firebase-tools
    ```
4.  Haber iniciado sesión en Firebase:
    ```bash
    firebase login
    ```

## 🛠️ Instalación y Configuración

1.  **Navegar a la carpeta del proyecto** (donde está este README).

2.  **Entrar a la carpeta de funciones**:
    ```bash
    cd functions
    ```

3.  **Crear y activar un entorno virtual** (opcional pero recomendado para desarrollo local):
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

4.  **Instalar dependencias**:
    ```bash
    pip install -r requirements.txt
    ```

## 💻 Ejecución Local (Emuladores)

Para probar la API en tu máquina sin subirla a la nube, utiliza la **Firebase Emulator Suite**. Esto levantará un servidor local que simula Cloud Functions y Firestore.

Desde la raíz del proyecto:

```bash
firebase emulators:start

```

La API estará disponible generalmente en:
`http://127.0.0.1:5001/ferrocode-c5bb9/us-central1/api_ferro`

*(Revisa la consola para confirmar el puerto y la URL exacta)*.

## ☁️ Despliegue a Producción

Para subir tu API a Google Cloud:

```bash
firebase deploy --only functions

```

Esto generará la URL pública de producción (ej: `https://us-central1-ferrocode-c5bb9.cloudfunctions.net/api_ferro`).

## 📡 Endpoints de la API

La API expone una única función principal (`api_ferro`) que enruta internamente a los siguientes endpoints:

### 1. Guardar Sesión de Juego

**POST** `/session`

Guarda el resumen consolidado al finalizar una partida.

**Cuerpo (JSON):**

```json
{
  "playerID": "jugador_123",
  "totalScore": 5000,
  "totalStars": [3, 2, 0, 1],
  "levelsCompleted": [
    {
      "levelNumber": 1,
      "score": 3000,
      "estrellasCondiciones": [true, true, true],
      "completionTime": 120.5,
      "completionDate": "2026-01-05T10:00:00.000",
      "levelStart": "2026-01-05T09:58:00.000",
      "levelEnd": "2026-01-05T10:00:00.000"
    }
  ],
  "sessionStart": "2026-01-05T09:50:00.000",
  "sessionEnd": "2026-01-05T10:05:00.000"
}

```

### 2. Registrar Log de Nivel (Telemetría)

**POST** `/log`

Registra eventos individuales por intento de nivel (victorias, derrotas, abandonos). Ideal para mapas de calor.

**Cuerpo (JSON):**

```json
{
  "playerID": "jugador_123",
  "sessionID": "sesion_uuid_unica",
  "levelNumber": 2,
  "status": "DERROTA",
  "causeOfFailure": "Descarrilamiento",
  "score": 500,
  "durationSeconds": 45.2,
  "budgetUsed": 1200.0,
  "trainTravelTime": 15.5,
  "clickData": [
    {"x": 100, "y": 250},
    {"x": 110, "y": 260}
  ],
  "timestamp": "2026-01-05T10:02:00.000"
}

```

## 📂 Estructura del Proyecto

* `firebase.json`: Configuración de despliegue de Firebase.
* `functions/`: Código fuente de la API (Python).
* `main.py`: Punto de entrada y definición de rutas Flask.
* `schemas.py`: Modelos Pydantic para validación.
* `database.py`: Conexión a Firestore.
* `requirements.txt`: Dependencias de Python.



```

```