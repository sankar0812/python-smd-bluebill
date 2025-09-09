Start MongoDB.
Start Flask API:

Upload single XML via Postman:
-------------------------------
POST http://localhost:5000/upload_xml
Body → form-data → key=file, type=File, choose XML file

Upload multiple XML files:
POST http://localhost:5000/upload_multiple_xml
Body → form-data → key=files, type=File, select multiple files

Download report:
GET http://localhost:5000/download_report
Downloads a dynamic Excel report with flattened fields

Features:
---------
Fully dynamic XML parsing → any structure works

Supports single & multiple XML uploads

Stores nested XML as JSON in MongoDB

Dynamic Excel report generation with flattened structure

Fully API-based → can integrate with Postman, frontend, or automation
