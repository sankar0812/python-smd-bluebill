Bluebill PDF Splitter & Uploader

Upload Pdf via Postman:
--------------------------------
POST http://localhost:5000/upload
Body → form-data → key=file, type=File, choose pdf file


🛠️ Tech Stack
--------------
Python 3.9+

FastAPI → API framework

Uvicorn → ASGI server

pdfplumber → Extract text from PDFs

PyPDF2 → Split and save PDF pages

boto3 → Upload to AWS S3 with KMS

ReportLab → (Optional) Generate dummy PDFs for testing

🚀 Features
------------
Upload a large PDF via FastAPI API (tested with Postman).

Automatically detect Customer IDs from PDF pages.

Split into per-customer PDFs dynamically.

Upload PDFs to S3 bucket in structured folders:

  s3://<bucket-name>/<YYYY-MM-DD>/<customer-id>/<file.pdf>

