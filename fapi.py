import os
from dotenv import load_dotenv
load_dotenv(os.path.join(os.getcwd(), '.env'))

from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import shutil

from pipeline import process_document, query_process

class QueryRequest(BaseModel):
    query: str

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Update with specific origins in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.mount("/static", StaticFiles(directory="static"), name="static")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/")
async def read_index():
    return FileResponse(os.path.join("static", "index.html"))


@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    # Save the uploaded file to disk
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    process_document(file_path)

    return JSONResponse({
        "filename": file.filename,
        "content_type": file.content_type,
        "saved_path": file_path,
        # "chunks": res
    })

@app.post("/query/")
async def query_text(request: QueryRequest):
    query = request.query
    res = query_process.search_and_answer(query)

    return JSONResponse({
        'query': query,
        "result": res
    })

