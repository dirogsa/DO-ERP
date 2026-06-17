# DO-ERP Backend

Backend escalable para DO-ERP con FastAPI. Esta arquitectura está diseñada para crecer con módulos y servicios adicionales.

## Estructura clave

- `app/main.py`: arranque de FastAPI y configuración global.
- `app/core/config.py`: configuración centralizada con variables de entorno.
- `app/db/session.py`: sesión de SQLAlchemy.
- `app/db/base.py`: base declarativa compartida para modelos.
- `app/models/user.py`: modelo de usuarios.
- `app/schemas/auth.py`: esquemas Pydantic para autenticación.
- `app/routers/auth.py`: endpoints de login y usuario.
- `app/routers/health.py`: endpoint de evaluación de salud.
- `app/services/`: lógica de negocio reutilizable.
- `app/utils/security.py`: utilidades de hashing y JWT.

## Inicio rápido

1. Crear entorno virtual:
   - `python -m venv .venv`
2. Activar entorno:
   - `.
\backend\.venv\Scripts\Activate.ps1` (PowerShell)
   - `.
\backend\.venv\Scripts\activate` (cmd)
3. Instalar dependencias:
   - `pip install -r requirements.txt`
4. Ejecutar servidor:
   - `uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`
5. Probar:
   - `http://localhost:8000/docs`
   - `http://localhost:8000/health`

## Mejora de escalabilidad

- Usa `app/services/` para separar lógica del negocio de los routers.
- Usa `app/routers/` para agrupar rutas por dominio.
- Usa variables de entorno con `.env` para configuración segura.
- Usa JWT para sesiones y acceso.
- Añade más módulos ERP en carpetas separadas como `app/routers/inventory.py`, `app/routers/sales.py` y `app/services/stock_service.py`.
