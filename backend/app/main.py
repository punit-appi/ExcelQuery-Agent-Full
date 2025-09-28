from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import io
import uvicorn
from . import db, agent

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/upload_excel/")
async def upload_excel(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        excel_data = pd.ExcelFile(io.BytesIO(contents))
        db.load_excel_to_db(excel_data)
        return {"status": "success", "sheets": excel_data.sheet_names}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/ask/")
async def ask_question(query: str):
    try:
        answer, chart = agent.answer_query(query)
        return {"answer": answer, "chart": chart}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
