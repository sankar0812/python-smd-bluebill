from flask import Flask, request, jsonify, send_file
from werkzeug.utils import secure_filename
import os
import yaml
from scripts.xml_to_dict import parse_xml_file
from scripts.mongo_store import store_order
from scripts.reports import generate_report
from pymongo import MongoClient
import uvicorn


app = Flask(__name__)

# Load config
with open("config/config.yaml") as f:
    config = yaml.safe_load(f)

UPLOAD_FOLDER = config["data_folder"]
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
ALLOWED_EXTENSIONS = {'xml'}

# MongoDB collection (direct access for dynamic store)
mongo_cfg = config["mongodb"]
client = MongoClient(host=mongo_cfg["host"])
db = client[mongo_cfg["db"]]
collection = db[mongo_cfg["collection"]]

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route("/upload_xml", methods=["POST"])
def upload_xml():
    """Upload single XML file via API"""
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        xml_dict = parse_xml_file(filepath)
        collection.insert_one(xml_dict)

        return jsonify({"message": "File uploaded successfully", "root_tag": list(xml_dict.keys())[0]})

    return jsonify({"error": "Invalid file type"}), 400

@app.route("/upload_multiple_xml", methods=["POST"])
def upload_multiple_xml():
    """Upload multiple XML files in one request"""
    if 'files' not in request.files:
        return jsonify({"error": "No files part"}), 400

    files = request.files.getlist('files')
    inserted = []

    for file in files:
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            xml_dict = parse_xml_file(filepath)
            collection.insert_one(xml_dict)
            inserted.append(list(xml_dict.keys())[0])

    return jsonify({"message": "Files uploaded", "root_tags": inserted})

@app.route("/download_report", methods=["GET"])
def download_report_endpoint():
    file_path = generate_report()
    if file_path:
        return send_file(file_path, as_attachment=True)
    else:
        return jsonify({"message": "No data to generate report"}), 404

@app.get("/")
def health_check():
    return jsonify({"status": "SMD API is running"}), 200


if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=5000, reload=True)
