import os
import shutil
import uuid
from fastapi import FastAPI, UploadFile, File, HTTPException, status
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from app.processor import process_document

app = FastAPI()

UPLOAD_DIR = "data/uploads"
REVIEWED_DIR = "data/adgm_docs"
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(REVIEWED_DIR, exist_ok=True)

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def root():
    return FileResponse("static/index.html")

@app.post("/upload/")
async def upload_doc(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".docx"):
        raise HTTPException(status_code=400, detail="Only .docx files are supported.")

    # Generate unique filename to avoid collisions
    unique_filename = f"{uuid.uuid4()}_{file.filename}"
    dest = os.path.join(UPLOAD_DIR, unique_filename)

    with open(dest, "wb") as f:
        shutil.copyfileobj(file.file, f)

    try:
        report, reviewed_doc_path = process_document(dest)
    except Exception as e:
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"detail": f"Error processing document: {str(e)}"}
        )

    return JSONResponse({
        "filename": file.filename,
        "reviewed_doc": os.path.basename(reviewed_doc_path),
        "report": report
    })

@app.get("/download/{filename}")
def download_file(filename: str):
    path = os.path.join(REVIEWED_DIR, filename)
    if not os.path.exists(path):
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(
        path,
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        filename=filename
    )
