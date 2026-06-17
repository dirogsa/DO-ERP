# DO-ERP

Proyecto ERP con backend en Python / FastAPI y frontend en Next.js + Tailwind.

## Estructura

- `backend/`: API FastAPI con autenticación y datos iniciales.
- `frontend-erp/`: interfaz de login con Next.js App Router y SEO básico.

## Arranque rápido

### Backend

1. Abrir `backend`.
2. Instalar dependencias:
   - `pip install -r requirements.txt`
3. Activar el entorno virtual local:
   - `backend\.venv\Scripts\activate` (cmd)
   - `backend\.venv\Scripts\Activate.ps1` (PowerShell)
3. Iniciar servidor:
   - `uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`
4. Probar API en:
   - `http://localhost:8000/docs`

### Frontend

1. Abrir `frontend-erp`.
2. Instalar dependencias:
   - `npm install`
3. Iniciar desarrollo:
   - `npm run dev`
4. Abrir la aplicación en:
   - `http://localhost:3000`

## Credenciales de prueba

- Usuario: `admin`
- Contraseña: `admin123`

## Notas

- El backend inicializa una base de datos SQLite simple en `backend/erp.db`.
- El frontend consume el endpoint `http://localhost:8000/auth/login`.
- Para producción, se recomienda cambiar `secret_key` y usar variables de entorno.
