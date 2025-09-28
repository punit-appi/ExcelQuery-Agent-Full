# ExcelQuery-Agent

## Backend setup (Windows Command Prompt)
```cmd
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r app/requirements.txt
# Make sure Postgres is running and accessible
# Update db.py connection string if needed
uvicorn app.main:app --reload
```

## Frontend setup
```cmd
cd frontend
npm install
npm run dev
```

Now open http://localhost:5173 to see the app.

## Sharing
To expose to internet for Vikas:
```cmd
ngrok http 5173
```
Copy the forwarding link and email it along with your GitHub repo link.
