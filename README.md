# Newsappv2

FastAPI web API project.

## Setup

1. Create and activate virtual environment:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:
```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

3. Run the development server:
```powershell
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Or run directly:
```powershell
python main.py
```

4. Open your browser:
- API root: http://127.0.0.1:8000
- Interactive docs: http://127.0.0.1:8000/docs
- Alternative docs: http://127.0.0.1:8000/redoc

## Endpoints

- `GET /` - Root welcome message
- `GET /health` - Health check
- `GET /api/example` - Example endpoint

## Development

To add new endpoints, edit `main.py` and add your route handlers.

## Environment Variables

Create a `.env` file for environment-specific configuration:
```
# Add your variables here
# EXAMPLE_VAR=value
```
