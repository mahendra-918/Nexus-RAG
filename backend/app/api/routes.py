from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.ingestion import process_document
from app.services.retrieval import query_engine
import os
import shutil

router = APIRouter()

# Ensure temp directory exists for file uploads
UPLOAD_DIR = "./temp_uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
        
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    
    # Save the uploaded file to disk temporarily
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    try:
        # Process the newly saved document 
        result = process_document(file_path)
        return {"message": "Document processed and inserted into Vector DB!", "details": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        # Optional: cleanup the file if you don't want to store raw PDFs
        # if os.path.exists(file_path):
        #     os.remove(file_path)
        pass


@router.post("/query")
async def query_document(query:str):
    result = query_engine(query)
    return {"message": "Query processed", "details": result}