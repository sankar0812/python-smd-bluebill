from fastapi import FastAPI, UploadFile, File
import shutil
import os
import json
from scripts.split_pdf import split_pdf_by_customer
from scripts.s3_upload import upload_file
import uvicorn

app = FastAPI()
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...), mapping_file: UploadFile = File(None)):
    # Save uploaded PDF
    pdf_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(pdf_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Load mapping if provided
    mapping = None
    if mapping_file:
        mapping_path = os.path.join(UPLOAD_DIR, mapping_file.filename)
        with open(mapping_path, "wb") as buffer:
            shutil.copyfileobj(mapping_file.file, buffer)
        with open(mapping_path, "r") as f:
            mapping = json.load(f)

    # Split PDF per customer
    customer_files = split_pdf_by_customer(pdf_path, mapping)

    # Upload to S3 with date and client id folder
    for customer, path in customer_files.items():
        upload_file(path, customer)

    return {"status": "success", "customers": list(customer_files.keys())}

@app.get("/")
def read_root():
    return {"message": "PDF Splitter API is running."}


if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=5000, reload=True)
