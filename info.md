

cd /d "D:\Projects 2.0\DO-ERP\backend"
.venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

cd /d "D:\Projects 2.0\DO-ERP\backend"
.venv\Scripts\activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000


Set-Location "D:\Projects 2.0\DO-ERP\backend"
.\.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000


taskkill /F /IM python.exe
taskkill /F /IM pythonw.exe